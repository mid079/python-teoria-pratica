# Soluzione 12.4: una funzione con le
# annotazioni, controllata con mypy
from decimal import Decimal


def valore_magazzino(
    prezzi: list[Decimal], copie: list[int]
) -> Decimal:
    """La somma di prezzo per copie, libro per libro."""
    totale = Decimal("0.00")
    for prezzo, quante in zip(prezzi, copie):
        totale += prezzo * quante
    return totale


print(valore_magazzino([Decimal("12.50"), Decimal("9.50")], [3, 4]))
