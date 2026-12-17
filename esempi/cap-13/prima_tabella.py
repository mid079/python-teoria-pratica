# prima_tabella.py: un database SQLite in un file, con una tabella per i libri
import sqlite3

connessione = sqlite3.connect("libreria.db")      # apre il file; se non c'è, lo crea
connessione.execute("""
    CREATE TABLE IF NOT EXISTS libri (
        isbn   TEXT PRIMARY KEY,
        titolo TEXT NOT NULL,
        prezzo INTEGER NOT NULL,
        copie  INTEGER NOT NULL
    )
""")
connessione.close()
print("Il database libreria.db è pronto")
