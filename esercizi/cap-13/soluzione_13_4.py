# Soluzione 13.4: il rifornimento dal distributore, tutto o niente
from capoverso.errori import LibroNonTrovato
from prova import apri_database

connessione = apri_database()


def rifornisci(arrivi):
    """Aggiunge le copie arrivate; se un ISBN
    non è nel catalogo, non aggiunge niente."""
    with connessione:
        for isbn, copie in arrivi:
            cursore = connessione.execute(
                "UPDATE libri SET copie = copie + ? WHERE isbn = ?",
                (copie, isbn),
            )
            if cursore.rowcount == 0:
                raise LibroNonTrovato(
                    f"l'ISBN {isbn} non è nel catalogo"
                )


def copie(isbn):
    return connessione.execute(
        "SELECT copie FROM libri WHERE isbn = ?", (isbn,)
    ).fetchone()[0]


try:
    rifornisci([("9788800000031", 5), ("9788800000093", 2)])
except LibroNonTrovato as errore:
    print(f"Rifornimento annullato: {errore}")
print(f"I Malavoglia: {copie('9788800000031')} copie")

rifornisci([("9788800000031", 5), ("9788800000055", 2)])
print(
    f"I Malavoglia: {copie('9788800000031')} copie, "
    f"La coscienza di Zeno: {copie('9788800000055')}"
)
