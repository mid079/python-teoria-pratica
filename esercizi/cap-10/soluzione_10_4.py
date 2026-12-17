# Soluzione 10.4: una nuova eccezione della famiglia di Capoverso
from decimal import Decimal, InvalidOperation


class CapoversoErrore(Exception):
    """Un problema previsto dal programma di Capoverso."""


class PrezzoNonValido(CapoversoErrore):
    """Un prezzo scritto male, o negativo."""


def prezzo_da_testo(testo):
    """Trasforma un prezzo scritto a mano in
    un Decimal, o solleva PrezzoNonValido."""
    try:
        prezzo = Decimal(testo.strip().replace(",", "."))
    except InvalidOperation:
        raise PrezzoNonValido(f"non è un prezzo: {testo}")
    if prezzo < 0:
        raise PrezzoNonValido(f"prezzo negativo: {testo}")
    return prezzo


for testo in ["12,50", "dodici", "-3"]:
    try:
        print(prezzo_da_testo(testo))
    except CapoversoErrore as errore:
        print(f"Scartato: {errore}")
