"""I test del database: i libri, le vendite e le transazioni."""
import sqlite3
from decimal import Decimal
from pathlib import Path

import pytest

from capoverso.catalogo import Catalogo
from capoverso.database import (
    carica_catalogo_db,
    da_centesimi,
    importa_storico,
    in_centesimi,
    piu_venduti,
    registra_vendita,
    riepilogo,
)
from capoverso.errori import GiacenzaInsufficiente
from capoverso.modelli import Vendita


@pytest.mark.parametrize(("euro", "centesimi"), [
    (Decimal("12.50"), 1250),
    (Decimal("0.99"), 99),
    (Decimal("7"), 700),
])
def test_centesimi_andata_e_ritorno(euro: Decimal, centesimi: int) -> None:
    assert in_centesimi(euro) == centesimi
    assert da_centesimi(centesimi) == euro


def test_catalogo_dal_database(database: sqlite3.Connection, catalogo: Catalogo) -> None:
    riletto = carica_catalogo_db(database)
    assert list(riletto) == list(catalogo)


def test_database_vuoto(database: sqlite3.Connection) -> None:
    assert riepilogo(database) == (0, Decimal("0.00"))
    assert piu_venduti(database) == []


def test_vendita_registrata(database: sqlite3.Connection, catalogo: Catalogo) -> None:
    vendita = Vendita(sconto=Decimal("1.10"))
    vendita.aggiungi(catalogo.libro("9788800000017"))
    vendita.aggiungi(catalogo.libro("9788800000062"))
    assert registra_vendita(database, vendita) == 1
    assert carica_catalogo_db(database).libro("9788800000017").copie == 2
    assert riepilogo(database) == (1, Decimal("20.90"))


def test_vendita_tutta_o_niente(database: sqlite3.Connection, catalogo: Catalogo) -> None:
    vendita = Vendita()
    vendita.aggiungi(catalogo.libro("9788800000062"))      # Cuore: ci sono copie
    vendita.aggiungi(catalogo.libro("9788800000031"))      # I Malavoglia: esaurito
    with pytest.raises(GiacenzaInsufficiente):
        registra_vendita(database, vendita)
    assert carica_catalogo_db(database).libro("9788800000062").copie == 4
    assert riepilogo(database) == (0, Decimal("0.00"))


def test_storico_e_classifica(database: sqlite3.Connection, tmp_path: Path) -> None:
    percorso = tmp_path / "storico.csv"
    percorso.write_text(
        "data,isbn,titolo,copie,prezzo\n"
        "2025-03-01,9788800000062,Cuore,1,9.50\n"
        "2025-03-02,9788800000017,I promessi sposi,2,12.50\n"
        "2025-03-02,9788800000062,Cuore,2,9.50\n",
        encoding="utf-8",
    )
    assert importa_storico(database, percorso) == 3
    assert piu_venduti(database, 1) == [("Cuore", 3)]
    assert riepilogo(database) == (3, Decimal("53.50"))
