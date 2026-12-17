# Una funzione può restituire due valori insieme, in una tupla
from decimal import Decimal


def piu_economico_e_piu_caro(prezzi):
    """Restituisce il prezzo più basso
    e quello più alto della lista."""
    return min(prezzi), max(prezzi)


prezzi = [
    Decimal("12.50"),
    Decimal("7.50"),
    Decimal("13.00"),
    Decimal("9.90"),
]
basso, alto = piu_economico_e_piu_caro(prezzi)
print(f"Dal più economico, {basso} euro, al più caro, {alto} euro")
