# Soluzione 9.3: una proprietà calcolata,
# il valore delle copie in magazzino
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Libro:
    titolo: str
    prezzo: Decimal
    copie: int = 0

    @property
    def valore_magazzino(self):
        """Il valore delle copie presenti:
        prezzo per numero di copie."""
        return self.prezzo * self.copie


catalogo = [
    Libro("I promessi sposi", Decimal("12.50"), 3),
    Libro("Cuore", Decimal("9.50"), 4),
    Libro("I Malavoglia", Decimal("10.50"), 0),
]
totale = Decimal("0.00")
for libro in catalogo:
    print(f"{libro.titolo}: {libro.valore_magazzino}")
    totale += libro.valore_magazzino
print(f"Valore del magazzino: {totale}")
