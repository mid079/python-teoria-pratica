"""Il database di Capoverso: i libri e le vendite in un file SQLite."""
import csv
import sqlite3
from decimal import Decimal
from pathlib import Path

from capoverso.catalogo import Catalogo
from capoverso.errori import GiacenzaInsufficiente
from capoverso.modelli import Libro, Vendita

# Le tabelle del database; IF NOT EXISTS le crea solo la prima volta
SCHEMA = """
CREATE TABLE IF NOT EXISTS libri (
    isbn    TEXT PRIMARY KEY,
    titolo  TEXT NOT NULL,
    autore  TEXT NOT NULL,
    editore TEXT NOT NULL,
    anno    INTEGER NOT NULL,
    genere  TEXT NOT NULL,
    prezzo  INTEGER NOT NULL,
    copie   INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS vendite (
    id      INTEGER PRIMARY KEY,
    data    TEXT NOT NULL DEFAULT (date('now', 'localtime')),
    sconto  INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS righe (
    id         INTEGER PRIMARY KEY,
    vendita_id INTEGER NOT NULL REFERENCES vendite (id),
    isbn       TEXT NOT NULL REFERENCES libri (isbn),
    copie      INTEGER NOT NULL,
    prezzo     INTEGER NOT NULL
);
"""


def in_centesimi(importo: Decimal) -> int:
    """Un importo in euro, come numero intero di centesimi: 12.50 diventa 1250."""
    return int(importo * 100)


def da_centesimi(centesimi: int) -> Decimal:
    """Un numero di centesimi, di nuovo in euro: 1250 diventa Decimal('12.50')."""
    return (Decimal(centesimi) / 100).quantize(Decimal("0.01"))


def connetti(percorso: Path | str) -> sqlite3.Connection:
    """Apre il database e crea le tabelle che mancano."""
    connessione = sqlite3.connect(percorso)
    connessione.execute("PRAGMA foreign_keys = ON")    # fa rispettare i REFERENCES
    connessione.executescript(SCHEMA)
    return connessione


def importa_catalogo(connessione: sqlite3.Connection, catalogo: Catalogo) -> None:
    """Scrive nella tabella libri tutti i libri del catalogo."""
    with connessione:
        for libro in catalogo:
            connessione.execute(
                "INSERT INTO libri VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (libro.isbn, libro.titolo, libro.autore, libro.editore,
                 libro.anno, libro.genere, in_centesimi(libro.prezzo), libro.copie),
            )


def importa_storico(connessione: sqlite3.Connection, percorso: Path) -> int:
    """Porta nel database le vendite dello storico, una vendita per riga; ne restituisce il numero."""
    importate = 0
    with open(percorso, encoding="utf-8", newline="") as file:
        with connessione:                           # tutto lo storico in una transazione
            for dati in csv.DictReader(file):
                cursore = connessione.execute(
                    "INSERT INTO vendite (data) VALUES (?)", (dati["data"],)
                )
                connessione.execute(
                    "INSERT INTO righe (vendita_id, isbn, copie, prezzo) VALUES (?, ?, ?, ?)",
                    (cursore.lastrowid, dati["isbn"], int(dati["copie"]),
                     in_centesimi(Decimal(dati["prezzo"]))),
                )
                importate += 1
    return importate


def carica_catalogo_db(connessione: sqlite3.Connection) -> Catalogo:
    """Legge i libri dal database e restituisce un oggetto Catalogo."""
    libri: list[Libro] = []
    cursore = connessione.execute(
        "SELECT isbn, titolo, autore, editore, anno, genere, prezzo, copie FROM libri"
    )
    for isbn, titolo, autore, editore, anno, genere, prezzo, copie in cursore:
        libri.append(Libro(isbn, titolo, autore, editore, anno, genere,
                           da_centesimi(prezzo), copie))
    return Catalogo(libri)


def registra_vendita(connessione: sqlite3.Connection, vendita: Vendita) -> int:
    """Registra la vendita e scarica le copie, tutto o niente; restituisce il numero della vendita."""
    with connessione:
        cursore = connessione.execute(
            "INSERT INTO vendite (sconto) VALUES (?)", (in_centesimi(vendita.sconto),)
        )
        numero = cursore.lastrowid                  # il numero dato alla vendita appena inserita
        assert numero is not None                   # dopo un INSERT c'è sempre: lo diciamo a mypy
        for riga in vendita.righe:
            scarico = connessione.execute(
                "UPDATE libri SET copie = copie - 1 WHERE isbn = ? AND copie > 0", (riga.isbn,)
            )
            if scarico.rowcount == 0:
                raise GiacenzaInsufficiente(f"{riga.titolo}: esaurito")
            connessione.execute(
                "INSERT INTO righe (vendita_id, isbn, copie, prezzo) VALUES (?, ?, 1, ?)",
                (numero, riga.isbn, in_centesimi(riga.prezzo)),
            )
    return numero


def riepilogo(connessione: sqlite3.Connection) -> tuple[int, Decimal]:
    """Il numero delle vendite e l'incasso, già tolti gli sconti."""
    vendite, sconti = connessione.execute(
        "SELECT COUNT(*), SUM(sconto) FROM vendite"
    ).fetchone()
    (lordo,) = connessione.execute("SELECT SUM(prezzo * copie) FROM righe").fetchone()
    if vendite == 0:                                    # senza righe, SUM restituisce None
        return 0, Decimal("0.00")
    incasso: Decimal = da_centesimi(lordo - sconti)
    return vendite, incasso


def piu_venduti(connessione: sqlite3.Connection, quanti: int = 3) -> list[tuple[str, int]]:
    """I titoli più venduti, con le copie, dal primo in giù."""
    cursore = connessione.execute("""
        SELECT libri.titolo, SUM(righe.copie) AS venduti
        FROM righe
        JOIN libri ON righe.isbn = libri.isbn
        GROUP BY libri.isbn
        ORDER BY venduti DESC
        LIMIT ?
    """, (quanti,))
    classifica: list[tuple[str, int]] = cursore.fetchall()
    return classifica
