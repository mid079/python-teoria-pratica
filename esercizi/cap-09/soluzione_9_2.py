# Soluzione 9.2: la stessa classe scritta
# come dataclass, con un valore predefinito
from dataclasses import dataclass


@dataclass
class Distributore:
    nome: str
    email: str
    giorni_consegna: int = 3

    def consegna_veloce(self):
        """True se il distributore consegna entro due giorni."""
        return self.giorni_consegna <= 2


print(Distributore("Libri del Nord", "ordini@librinord.example", 2))
print(
    Distributore(
        "Carta e Inchiostro", "info@cartaeinchiostro.example"
    )
)
