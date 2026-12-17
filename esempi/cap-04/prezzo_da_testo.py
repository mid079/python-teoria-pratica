# Una funzione con un parametro, che
# restituisce un valore con return
from decimal import Decimal


def prezzo_da_testo(testo):
    """Trasforma un prezzo scritto a mano, con
    la virgola o con il punto, in un Decimal."""
    return Decimal(testo.replace(",", "."))


primo = prezzo_da_testo("16,90")
secondo = prezzo_da_testo("12.90")
print("Totale:", primo + secondo)
