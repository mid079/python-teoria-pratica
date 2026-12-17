# Soluzione 4.2: il prezzo di un libro dopo lo sconto
from decimal import Decimal, ROUND_HALF_UP


def calcola_sconto(totale, percentuale=Decimal("5")):
    """Lo sconto in euro sul totale, arrotondato
    al centesimo come alla cassa."""
    sconto = totale * percentuale / 100
    return sconto.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def prezzo_scontato(prezzo, percentuale=Decimal("5")):
    """Il prezzo meno lo sconto: una
    funzione che ne usa un'altra."""
    return prezzo - calcola_sconto(prezzo, percentuale)


print(prezzo_scontato(Decimal("12.50")))
print(prezzo_scontato(Decimal("12.50"), Decimal("10")))
print(prezzo_scontato(Decimal("8.90"), percentuale=Decimal("20")))
