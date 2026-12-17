# @dataclass: Python scrive da solo
# __init__, __repr__ e il confronto con ==
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Libro:
    titolo: str
    autore: str
    prezzo: Decimal
    copie: int = 0                       # un valore predefinito


cuore = Libro("Cuore", "Edmondo De Amicis", Decimal("9.50"), 4)
nuovo = Libro("Myricae", "Giovanni Pascoli", Decimal("7.50"))
print(cuore)
print(nuovo)
print(
    cuore == Libro("Cuore", "Edmondo De Amicis", Decimal("9.50"), 4)
)
