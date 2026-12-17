"""Soluzioni degli esercizi 12.1, 12.2 e 12.3: test da eseguire
dalla cartella capoverso con uv run pytest ../esercizi/cap-12"""
from decimal import Decimal

import pytest

from capoverso.banco import euro, riga
from capoverso.catalogo import Catalogo
from capoverso.errori import CapoversoErrore, IsbnNonValido
from capoverso.modelli import Libro, Vendita


# Soluzione 12.1: la funzione euro, con parametrize
@pytest.mark.parametrize(("importo", "atteso"), [
    (Decimal("9.5"), "9,50"),
    (Decimal("12"), "12,00"),
    (Decimal("0.07"), "0,07"),
    (Decimal("-1.13"), "-1,13"),
])
def test_euro(importo: Decimal, atteso: str) -> None:
    assert euro(importo) == atteso


def test_riga_lunga_34_caratteri() -> None:
    assert len(riga("Cuore", Decimal("9.50"))) == 34


# Soluzione 12.2: una vendita vuota
def test_vendita_vuota() -> None:
    vendita = Vendita()
    assert vendita.totale == Decimal("0.00")
    assert vendita.pagato == Decimal("0.00")
    assert vendita.come_dizionario() == {
        "righe": [],
        "sconto": "0.00",
        "pagato": "0.00",
    }


# Soluzione 12.3: un ISBN con le
# lettere, e la famiglia delle eccezioni
def test_isbn_con_lettere() -> None:
    catalogo = Catalogo(
        [
            Libro(
                "9788800000062",
                "Cuore",
                "Edmondo De Amicis",
                "Il Ponte",
                2022,
                "ragazzi",
                Decimal("9.50"),
                4,
            ),
        ]
    )
    with pytest.raises(IsbnNonValido):
        catalogo.libro("97888000000AB")
    # anche l'antenato la raccoglie
    with pytest.raises(CapoversoErrore):
        catalogo.libro("97888000000AB")
