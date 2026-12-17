# frozen=True: un oggetto che, una volta
# creato, non si può più modificare
from dataclasses import FrozenInstanceError, dataclass
from decimal import Decimal


@dataclass(frozen=True)
class RigaVendita:
    titolo: str
    prezzo: Decimal


riga = RigaVendita("Cuore", Decimal("9.50"))
try:
    riga.prezzo = Decimal("1.00")
except FrozenInstanceError as errore:
    print(f"Errore: {errore}")
print(riga)
