# Soluzione 2.2: la tabella dei prezzi con lo sconto tessera
from decimal import Decimal, ROUND_HALF_UP

for euro in range(10, 31, 5):             # 10, 15, 20, 25, 30
    prezzo = Decimal(euro)                # un intero diventa un Decimal esatto
    scontato = (prezzo * Decimal("0.95")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    print(f"{prezzo:>8.2f}{scontato:>10.2f}")
