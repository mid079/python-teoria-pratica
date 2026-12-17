# @property: un metodo che si legge
# come un attributo, senza parentesi
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


@dataclass
class Libro:
    titolo: str
    prezzo: Decimal
    copie: int = 0

    @property
    def disponibile(self):
        return self.copie > 0

    @property
    def prezzo_tessera(self):
        """Il prezzo con il 5% di sconto,
        arrotondato al centesimo."""
        sconto = (self.prezzo * 5 / 100).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        return self.prezzo - sconto


promessi = Libro("I promessi sposi", Decimal("12.50"), 3)
print(promessi.disponibile)
print(promessi.prezzo_tessera)
promessi.copie = 0
print(promessi.disponibile)
