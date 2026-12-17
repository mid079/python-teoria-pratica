# Soluzione 7.3: una funzione che rifiuta
# le percentuali di sconto fuori misura
from decimal import Decimal, ROUND_HALF_UP


def calcola_sconto(totale, percentuale=Decimal("5")):
    """Lo sconto in euro sul totale; la
    percentuale deve stare fra 0 e 50."""
    if percentuale < 0 or percentuale > 50:
        raise ValueError(f"percentuale non ammessa: {percentuale}%")
    sconto = totale * percentuale / 100
    return sconto.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


for percentuale in [
    Decimal("5"),
    Decimal("60"),
    Decimal("-2"),
    Decimal("10"),
]:
    try:
        print(calcola_sconto(Decimal("40.00"), percentuale))
    except ValueError as errore:
        print(f"Errore: {errore}")
