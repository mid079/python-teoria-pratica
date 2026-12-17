# update.py: cambiare i valori di righe che esistono già
from libreria_prova import apri_libreria

connessione = apri_libreria()
cursore = connessione.execute(
    "UPDATE libri SET copie = copie - 1 WHERE isbn = ?",
    ("9788800000062",),
)
print(f"Righe cambiate: {cursore.rowcount}")
print(
    connessione.execute(
        "SELECT copie FROM libri WHERE isbn = ?", ("9788800000062",)
    ).fetchone()
)

# Con la condizione sulle copie, un
# libro esaurito non scende sotto zero
cursore = connessione.execute(
    "UPDATE libri SET copie = copie "
    "- 1 WHERE isbn = ? AND copie > 0",
    ("9788800000031",),
)
print(f"Righe cambiate: {cursore.rowcount}")
