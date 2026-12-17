# transazione.py: una vendita di più libri, tutta o niente
from libreria_prova import apri_libreria

connessione = apri_libreria()


def copie(isbn):
    return connessione.execute("SELECT copie FROM libri WHERE isbn = ?", (isbn,)).fetchone()[0]


def vendi(isbn_venduti):
    """Scarica una copia per ogni ISBN; se un libro è esaurito, non scarica niente."""
    with connessione:                              # commit alla fine, rollback se c'è un errore
        for isbn in isbn_venduti:
            cursore = connessione.execute(
                "UPDATE libri SET copie = copie - 1 WHERE isbn = ? AND copie > 0", (isbn,)
            )
            if cursore.rowcount == 0:
                raise ValueError(f"{isbn}: esaurito")


print(f"Prima: Cuore {copie('9788800000062')}, I Malavoglia {copie('9788800000031')}")
try:
    vendi(["9788800000062", "9788800000031"])      # Cuore c'è, I Malavoglia è esaurito
except ValueError as errore:
    print(f"Vendita annullata: {errore}")
print(f"Dopo:  Cuore {copie('9788800000062')}, I Malavoglia {copie('9788800000031')}")

vendi(["9788800000062", "9788800000017"])          # questa volta ci sono tutti e due
print(f"Dopo la seconda vendita: Cuore {copie('9788800000062')}")
