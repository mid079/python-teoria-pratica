# field(default_factory=list): ogni
# vendita ha la sua lista di righe, nuova
from dataclasses import dataclass, field
from decimal import Decimal


@dataclass
class Vendita:
    titoli: list[str] = field(default_factory=list)
    sconto: Decimal = Decimal("0.00")


prima = Vendita()
seconda = Vendita()
prima.titoli.append("Cuore")
print(prima)
print(seconda)
