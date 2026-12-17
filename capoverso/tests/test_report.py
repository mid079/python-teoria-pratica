"""I test dei report, sullo storico vero del
2025 e su piccole tabelle scritte a mano."""
from datetime import date

import pandas as pd
import pytest
from sqlmodel import Session

from capoverso.banco import FILE_CATALOGO
from capoverso.catalogo import carica_catalogo
from capoverso.database import (
    crea_motore,
    importa_catalogo,
    importa_storico,
)
from capoverso.report import (
    del_mese,
    leggi_libri,
    leggi_vendite,
    libri_fermi,
    venduto_per,
    venduto_per_mese,
)
from capoverso.statistiche import FILE_STORICO


@pytest.fixture(scope="module")
def vendite_e_libri() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Il catalogo e lo storico veri, in un database
    in memoria, letti una volta per tutti i test."""
    motore = crea_motore("sqlite://")
    with Session(motore) as sessione:
        importa_catalogo(sessione, carica_catalogo(FILE_CATALOGO))
        importa_storico(sessione, FILE_STORICO)
    return leggi_vendite(motore), leggi_libri(motore)


def test_incasso_di_dicembre(
    vendite_e_libri: tuple[pd.DataFrame, pd.DataFrame],
) -> None:
    vendite, _ = vendite_e_libri
    dicembre = del_mese(vendite, pd.Period("2025-12"))
    per_editore = venduto_per(dicembre, "editore")
    assert per_editore.index.tolist() == [
        "Il Ponte",
        "Edizioni Lanterna",
        "Edizioni del Borgo",
    ]
    # come nel capitolo 11
    assert per_editore["incasso"].sum() == pytest.approx(1045.90)


def test_mese_per_mese(
    vendite_e_libri: tuple[pd.DataFrame, pd.DataFrame],
) -> None:
    vendite, _ = vendite_e_libri
    per_mese = venduto_per_mese(vendite)
    assert len(per_mese) == 12
    # gennaio
    assert per_mese["incasso"].iloc[0] == pytest.approx(1452.50)


def test_libri_fermi(
    vendite_e_libri: tuple[pd.DataFrame, pd.DataFrame],
) -> None:
    vendite, libri = vendite_e_libri
    fermi = libri_fermi(libri, vendite, date(2025, 10, 1))
    assert fermi["titolo"].tolist() == ["Myricae", "Il piacere"]


def test_un_libro_mai_venduto_e_fermo() -> None:
    libri = pd.DataFrame({"isbn": ["1", "2"], "titolo": ["A", "B"],
                          "editore": ["X", "X"], "copie": [1, 1]})
    vendite = pd.DataFrame(
        {"isbn": ["1"], "data": pd.to_datetime(["2025-12-01"])}
    )
    assert libri_fermi(libri, vendite, date(2025, 11, 1))[
        "titolo"
    ].tolist() == ["B"]
