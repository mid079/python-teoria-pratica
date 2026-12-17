# Un parametro con un valore predefinito
from decimal import Decimal, ROUND_HALF_UP


def calcola_sconto(totale, percentuale=Decimal("5")):
    """Lo sconto in euro sul totale, arrotondato al centesimo come alla cassa."""
    sconto = totale * percentuale / 100
    return sconto.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


totale = Decimal("39.70")
print(calcola_sconto(totale))                              # 5%, il valore predefinito
print(calcola_sconto(totale, Decimal("10")))               # 10%
print(calcola_sconto(totale, percentuale=Decimal("10")))   # 10%, con il nome
