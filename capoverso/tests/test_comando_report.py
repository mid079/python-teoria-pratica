"""I test del comando report: le opzioni,
le settimane, il testo del report."""
from datetime import date

import pandas as pd
import pytest
from sqlmodel import Session

from capoverso.banco import FILE_CATALOGO
from capoverso.catalogo import carica_catalogo
from capoverso.comando_report import leggi_argomenti, prepara
from capoverso.database import (
    crea_motore,
    importa_catalogo,
    importa_storico,
)
from capoverso.foglio import allegato_excel
from capoverso.report import (
    fra,
    leggi_libri,
    leggi_vendite,
    settimana_prima,
)
from capoverso.statistiche import FILE_STORICO


@pytest.fixture(scope="module")
def vendite_e_libri() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Il catalogo e lo storico veri, in un database in memoria."""
    motore = crea_motore("sqlite://")
    with Session(motore) as sessione:
        importa_catalogo(sessione, carica_catalogo(FILE_CATALOGO))
        importa_storico(sessione, FILE_STORICO)
    return leggi_vendite(motore), leggi_libri(motore)


@pytest.mark.parametrize(
    "giorno",
    [date(2025, 12, 29), date(2025, 12, 31), date(2026, 1, 4)],
)
def test_settimana_prima(giorno: date) -> None:
    assert settimana_prima(giorno) == (
        date(2025, 12, 22),
        date(2025, 12, 28),
    )


def test_fra_comprende_gli_estremi() -> None:
    vendite = pd.DataFrame(
        {
            "data": pd.to_datetime(
                [
                    "2025-12-21",
                    "2025-12-22",
                    "2025-12-28",
                    "2025-12-29",
                ]
            )
        }
    )
    assert (
        len(fra(vendite, date(2025, 12, 22), date(2025, 12, 28)))
        == 2
    )


def test_opzioni() -> None:
    opzioni = leggi_argomenti(
        ["--settimana", "--giorno", "2025-12-29", "--invia"]
    )
    assert opzioni.settimana and opzioni.invia
    assert opzioni.giorno == date(2025, 12, 29)
    assert leggi_argomenti(["--mese", "2025-11"]).mese == pd.Period(
        "2025-11"
    )


@pytest.mark.parametrize(
    "sbagliate",
    [["--mese", "2025-13"], ["--mese", "2025-12", "--settimana"]],
)
def test_opzioni_sbagliate(sbagliate: list[str]) -> None:
    # argparse si ferma con il codice 2
    with pytest.raises(SystemExit) as uscita:
        leggi_argomenti(sbagliate)
    assert uscita.value.code == 2


def test_report_della_settimana(
    vendite_e_libri: tuple[pd.DataFrame, pd.DataFrame],
) -> None:
    vendite, libri = vendite_e_libri
    titolo, testo, periodo = prepara(
        leggi_argomenti(["--settimana", "--giorno", "2025-12-29"]),
        vendite,
        libri,
    )
    assert (
        titolo
        == "Report della settimana dal 22 "
           "dicembre 2025 al 28 dicembre 2025"
    )
    assert (
        "31 righe vendute, 42 copie, incasso 430,60 euro" in testo
    )
    assert len(periodo) == 31
    # un file .xlsx è un archivio zip
    assert allegato_excel(periodo)[:2] == b"PK"


def test_settimana_senza_vendite(
    vendite_e_libri: tuple[pd.DataFrame, pd.DataFrame],
) -> None:
    vendite, libri = vendite_e_libri
    _, testo, _ = prepara(
        leggi_argomenti(["--settimana", "--giorno", "2026-03-02"]),
        vendite,
        libri,
    )
    assert "Nessuna vendita nel periodo." in testo
