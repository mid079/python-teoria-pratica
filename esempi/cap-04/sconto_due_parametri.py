# Una funzione con due parametri: il totale e la percentuale di sconto
from decimal import Decimal, ROUND_HALF_UP


def calcola_sconto(totale, percentuale):
    sconto = totale * percentuale / 100                         # lo sconto esatto
    return sconto.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)  # al centesimo


print(calcola_sconto(Decimal("39.70"), Decimal("5")))
print(calcola_sconto(Decimal("39.70"), Decimal("10")))
