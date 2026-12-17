# due_casse.py: due casse aperte sullo stesso
# database, e un libro di cui resta una copia
from pathlib import Path

from capoverso.banco import FILE_CATALOGO
from capoverso.catalogo import carica_catalogo
from capoverso.database import (
    carica_catalogo_db,
    connetti,
    importa_catalogo,
    registra_vendita,
)
from capoverso.errori import GiacenzaInsufficiente
from capoverso.modelli import Vendita

percorso = Path(__file__).parent / "due_casse.db"
# ogni prova parte da un database nuovo
percorso.unlink(missing_ok=True)
importa_catalogo(connetti(percorso), carica_catalogo(FILE_CATALOGO))

# Le due casse si collegano allo stesso
# file, e leggono lo stesso catalogo
cassa_1 = connetti(percorso)
cassa_2 = connetti(percorso)
catalogo_1 = carica_catalogo_db(cassa_1)
catalogo_2 = carica_catalogo_db(cassa_2)
print(
    "Zeno per la cassa 1: "
    f"{catalogo_1.libro('9788800000055').copie} copia"
)
print(
    "Zeno per la cassa 2: "
    f"{catalogo_2.libro('9788800000055').copie} copia"
)

vendita_1 = Vendita()
vendita_1.aggiungi(catalogo_1.libro("9788800000055"))
print(
    "Cassa 1: vendita n. "
    f"{registra_vendita(cassa_1, vendita_1)} registrata"
)

vendita_2 = Vendita()
vendita_2.aggiungi(catalogo_2.libro("9788800000055"))
try:
    registra_vendita(cassa_2, vendita_2)
except GiacenzaInsufficiente as errore:
    print(f"Cassa 2: vendita annullata: {errore}")
