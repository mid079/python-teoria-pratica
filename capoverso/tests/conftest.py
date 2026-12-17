"""Le fixture condivise dai test di Capoverso."""
import sqlite3
from collections.abc import Iterator
from decimal import Decimal

import pytest

from capoverso.catalogo import Catalogo
from capoverso.database import connetti, importa_catalogo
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


@pytest.fixture
def database(catalogo: Catalogo) -> Iterator[sqlite3.Connection]:
    """Un database in memoria con i libri del catalogo di prova."""
    connessione = connetti(":memory:")
    importa_catalogo(connessione, catalogo)
    yield connessione                        # il test usa il database...
    connessione.close()                      # ...poi la fixture lo chiude
