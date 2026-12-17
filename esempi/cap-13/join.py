# join.py: due tabelle collegate, lette insieme
from libreria_prova import apri_libreria

connessione = apri_libreria()
connessione.execute("""
    CREATE TABLE righe (
        id     INTEGER PRIMARY KEY,
        isbn   TEXT NOT NULL REFERENCES libri (isbn),
        copie  INTEGER NOT NULL
    )
""")
connessione.executemany(
    "INSERT INTO righe (isbn, copie) VALUES (?, ?)",
    [
        ("9788800000062", 1),
        ("9788800000017", 2),
        ("9788800000062", 1),
    ],
)

print(connessione.execute("SELECT * FROM righe").fetchall())

# JOIN affianca a ogni riga venduta la
# riga del libro con lo stesso ISBN
cursore = connessione.execute("""
    SELECT righe.id, libri.titolo, righe.copie
    FROM righe
    JOIN libri ON righe.isbn = libri.isbn
""")
for numero, titolo, copie in cursore:
    print(f"riga {numero}: {titolo}, copie {copie}")
