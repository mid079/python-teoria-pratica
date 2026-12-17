"""Le fixture condivise dai test di Capoverso."""
from decimal import Decimal

import pytest

from capoverso.catalogo import Catalogo
from capoverso.modelli import Libro


@pytest.fixture
def catalogo() -> Catalogo:
    """Un piccolo catalogo di prova, nuovo per ogni test."""
    return Catalogo([
        Libro("9788800000017", "I promessi sposi", "Alessandro Manzoni",
              "Edizioni Lanterna", 2019, "romanzo", Decimal("12.50"), 3),
        Libro("9788800000031", "I Malavoglia", "Giovanni Verga",
              "Il Ponte", 2018, "romanzo", Decimal("10.50"), 0),
        Libro("9788800000062", "Cuore", "Edmondo De Amicis",
              "Il Ponte", 2022, "ragazzi", Decimal("9.50"), 4),
    ])
