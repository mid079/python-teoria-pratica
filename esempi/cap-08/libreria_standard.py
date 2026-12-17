# La libreria standard: moduli che
# arrivano con Python, pronti da importare
import statistics
from decimal import Decimal

prezzi = [
    Decimal("12.50"),
    Decimal("9.90"),
    Decimal("10.50"),
    Decimal("8.90"),
    Decimal("13.00"),
]
print("Prezzo medio:", statistics.mean(prezzi))
print("Prezzo mediano:", statistics.median(prezzi))
