# inserire.py: aggiungere una riga a una tabella, con i parametri
import sqlite3

connessione = sqlite3.connect(":memory:")          # un database in memoria, solo per provare
connessione.execute("""
    CREATE TABLE libri (
        isbn   TEXT PRIMARY KEY,
        titolo TEXT NOT NULL,
        prezzo INTEGER NOT NULL,
        copie  INTEGER NOT NULL
    )
""")

# I punti interrogativi sono i posti dei valori, che arrivano nella tupla
connessione.execute(
    "INSERT INTO libri (isbn, titolo, prezzo, copie) VALUES (?, ?, ?, ?)",
    ("9788800000017", "I promessi sposi", 1250, 3),
)
connessione.commit()                               # rende definitive le modifiche

print(connessione.execute("SELECT * FROM libri").fetchall())
