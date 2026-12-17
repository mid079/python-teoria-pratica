# test_sconto.py: i test della funzione calcola_sconto
from decimal import Decimal

from sconto import calcola_sconto


def test_sconto_tondo():
    assert calcola_sconto(Decimal("20.00")) == Decimal("1.00")


def test_sconto_da_arrotondare():
    assert calcola_sconto(Decimal("22.50")) == Decimal("1.13")
