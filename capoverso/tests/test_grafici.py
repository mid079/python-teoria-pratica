"""I test dei grafici e del file Excel: si controlla
che cosa c'è disegnato e scritto, non l'aspetto."""
from collections.abc import Iterator
from pathlib import Path

import matplotlib.style
import pandas as pd
import pytest
from openpyxl import load_workbook
from sqlmodel import Session

from capoverso.banco import FILE_CATALOGO
from capoverso.catalogo import carica_catalogo
from capoverso.database import (
    crea_motore,
    importa_catalogo,
    importa_storico,
)
from capoverso.foglio import FORMATO_EURO, esporta_excel
from capoverso.grafici import (
    FILE_STILE,
    grafico_classifica,
    grafico_generi,
    grafico_incasso,
)
from capoverso.report import (
    leggi_libri,
    leggi_vendite,
    venduto_per_mese,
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


@pytest.fixture(autouse=True)
def stile() -> Iterator[None]:
    """Ogni test disegna con lo stile di
    Capoverso, come il comando esporta."""
    with matplotlib.style.context(FILE_STILE):
        yield


def test_grafico_incasso(
    vendite_e_libri: tuple[pd.DataFrame, pd.DataFrame],
) -> None:
    vendite, _ = vendite_e_libri
    asse = grafico_incasso(venduto_per_mese(vendite), 2025).axes[0]
    assert len(asse.get_xticks()) == 12  # un mese per tacca
    assert (
        asse.get_title(loc="left") == "Incasso mese per mese, 2025"
    )
    # il mese migliore, gennaio
    assert asse.texts[0].get_text() == "1452,50 euro"


def test_grafico_generi(
    vendite_e_libri: tuple[pd.DataFrame, pd.DataFrame],
) -> None:
    vendite, _ = vendite_e_libri
    asse = grafico_generi(vendite).axes[0]
    # quattro trimestri, tre generi
    assert len(asse.patches) == 4 * 3
    legenda = asse.get_legend()
    assert legenda is not None
    assert [testo.get_text() for testo in legenda.get_texts()] == [
        "poesia",
        "ragazzi",
        "romanzo",
    ]


def test_grafico_classifica(
    vendite_e_libri: tuple[pd.DataFrame, pd.DataFrame],
) -> None:
    vendite, _ = vendite_e_libri
    asse = grafico_classifica(vendite).axes[0]
    titoli = [
        etichetta.get_text() for etichetta in asse.get_yticklabels()
    ]
    # il più venduto sta in alto
    assert titoli[-1] == "I promessi sposi"


def test_file_excel(
    vendite_e_libri: tuple[pd.DataFrame, pd.DataFrame],
    tmp_path: Path,
) -> None:
    vendite, libri = vendite_e_libri
    percorso = tmp_path / "vendite.xlsx"
    esporta_excel(vendite, libri, percorso)
    cartella = load_workbook(percorso)
    assert cartella.sheetnames == [
        "Mesi",
        "Editori",
        "Generi",
        "Libri fermi",
    ]
    mesi = cartella["Mesi"]
    assert mesi["A2"].value == "gennaio 2025"
    assert mesi["C2"].value == pytest.approx(1452.50)
    assert mesi["C2"].number_format == FORMATO_EURO
    assert cartella["Libri fermi"]["A2"].value == "Myricae"
