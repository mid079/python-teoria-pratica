# fstring_pericolosa.py: perché i valori
# non si scrivono dentro il testo SQL
import sqlite3

connessione = sqlite3.connect(":memory:")
connessione.execute("""
    CREATE TABLE libri (
        isbn   TEXT PRIMARY KEY,
        titolo TEXT NOT NULL,
        prezzo INTEGER NOT NULL,
        copie  INTEGER NOT NULL
    )
""")

titolo = "L'isola di Arturo"
# Sbagliato: il titolo finisce dentro il testo del comando SQL
connessione.execute(
    "INSERT INTO libri VALUES "
    f"('9788800000093', '{titolo}', 1200, 2)"
)
