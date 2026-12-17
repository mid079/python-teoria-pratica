# sconto.py: una funzione con un errore
# nascosto, da scoprire con un test
from decimal import Decimal


def calcola_sconto(totale, percentuale=Decimal("5")):
    sconto = totale * percentuale / 100
    # manca rounding=ROUND_HALF_UP
    return sconto.quantize(Decimal("0.01"))
