"""I test della pulizia e della verifica degli ISBN."""
import pytest

from capoverso.catalogo import pulisci_isbn, valida_isbn


def test_isbn_valido() -> None:
    assert valida_isbn("9788800000017")


def test_isbn_con_ultima_cifra_sbagliata() -> None:
    assert not valida_isbn("9788800000018")


def test_pulizia_di_trattini_e_spazi() -> None:
    assert pulisci_isbn("978-88 00000-01-7") == "9788800000017"


@pytest.mark.parametrize("isbn", [
    "",                     # vuoto
    "97888000000",          # troppo corto
    "97888000000171",       # troppo lungo
    "97888000000AB",        # con delle lettere
    "978-88-00000-01-7",    # con i trattini, non ancora pulito
])
def test_isbn_non_validi(isbn: str) -> None:
    assert not valida_isbn(isbn)


@pytest.mark.parametrize("isbn", [
    "9788800000017",
    "9788800000024",
    "9788800000086",
    "9780000000002",        # la cifra di controllo vale 2
    "9788800000000",        # un caso in cui la cifra di controllo vale 0
])
def test_isbn_validi(isbn: str) -> None:
    assert valida_isbn(isbn)
