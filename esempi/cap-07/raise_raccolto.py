# except ... as errore: chi chiama la funzione
# raccoglie l'eccezione e ne legge il messaggio
from decimal import Decimal


def prezzo_da_testo(testo):
    """Trasforma un prezzo scritto a mano in
    un Decimal; rifiuta i prezzi negativi."""
    prezzo = Decimal(testo.replace(",", "."))
    if prezzo < 0:
        raise ValueError(f"prezzo negativo: {testo}")
    return prezzo


for testo in ["12,50", "-3", "8.90"]:
    try:
        print(prezzo_da_testo(testo))
    except ValueError as errore:
        print(f"Scartato, {errore}")
