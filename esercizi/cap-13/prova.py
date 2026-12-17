# prova.py: un database in memoria con il catalogo
# e lo storico di Capoverso, per gli esercizi
import csv
import sqlite3
from decimal import Decimal
from pathlib import Path

# I file dei dati del progetto, a
# partire dalla cartella degli esercizi
CARTELLA_DATI = (
    Path(__file__).parent.parent.parent
    / "capoverso"
    / "src"
    / "capoverso"
    / "dati"
)

# Le stesse tabelle del modulo database del capitolo 13
SCHEMA = """
CREATE TABLE libri (
    isbn TEXT PRIMARY KEY, titolo TEXT NOT NULL,
    autore TEXT NOT NULL,
    editore TEXT NOT NULL, anno INTEGER NOT NULL,
    genere TEXT NOT NULL,
    prezzo INTEGER NOT NULL, copie INTEGER NOT NULL
);
CREATE TABLE vendite (
    id INTEGER PRIMARY KEY, data TEXT NOT NULL,
    sconto INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE righe (
    id INTEGER PRIMARY KEY,
    vendita_id INTEGER NOT NULL REFERENCES vendite (id),
    isbn TEXT NOT NULL REFERENCES libri (isbn),
    copie INTEGER NOT NULL, prezzo INTEGER NOT NULL
);
"""


def centesimi(testo):
    """Un prezzo scritto nel CSV, come 12.50, in centesimi: 1250."""
    return int(Decimal(testo) * 100)


def euro(centesimi):
    """Un importo in centesimi scritto
    all'italiana: 1250 diventa 12,50."""
    return f"{Decimal(centesimi) / 100:.2f}".replace(".", ",")


def apri_database():
    """Lo stesso contenuto di uv run importa-dati,
    ma in memoria: il database vero non si tocca."""
    connessione = sqlite3.connect(":memory:")
    connessione.executescript(SCHEMA)
    with connessione:
        with open(
            CARTELLA_DATI / "catalogo.csv",
            encoding="utf-8",
            newline="",
        ) as file:
            for dati in csv.DictReader(file):
                connessione.execute(
                    "INSERT INTO libri VALUES "
                    "(?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        dati["isbn"],
                        dati["titolo"],
                        dati["autore"],
                        dati["editore"],
                        int(dati["anno"]),
                        dati["genere"],
                        centesimi(dati["prezzo"]),
                        int(dati["copie"]),
                    ),
                )
        with open(
            CARTELLA_DATI / "storico.csv",
            encoding="utf-8",
            newline="",
        ) as file:
            for dati in csv.DictReader(file):
                cursore = connessione.execute(
                    "INSERT INTO vendite (data) VALUES (?)",
                    (dati["data"],),
                )
                connessione.execute(
                    "INSERT INTO righe (vendita_id, isbn, "
                    "copie, prezzo) VALUES (?, ?, ?, ?)",
                    (
                        cursore.lastrowid,
                        dati["isbn"],
                        int(dati["copie"]),
                        centesimi(dati["prezzo"]),
                    ),
                )
    return connessione
