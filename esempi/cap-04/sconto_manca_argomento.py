# Chiamare una funzione dimenticando
# un argomento: un errore previsto
from decimal import Decimal, ROUND_HALF_UP


def calcola_sconto(totale, percentuale):
    sconto = totale * percentuale / 100
    return sconto.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


print(calcola_sconto(Decimal("39.70")))
