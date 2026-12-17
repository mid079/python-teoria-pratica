# raise: una funzione che segnala un problema
# invece di restituire un valore sbagliato
from decimal import Decimal


def prezzo_da_testo(testo):
    """Trasforma un prezzo scritto a mano in
    un Decimal; rifiuta i prezzi negativi."""
    prezzo = Decimal(testo.replace(",", "."))
    if prezzo < 0:
        raise ValueError(f"prezzo negativo: {testo}")
    return prezzo


print(prezzo_da_testo("12,50"))
print(prezzo_da_testo("-3"))
