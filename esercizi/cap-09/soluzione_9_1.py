# Soluzione 9.1: una classe scritta a
# mano, con __init__, un metodo e __str__
class Distributore:
    def __init__(self, nome, email, giorni_consegna):
        self.nome = nome
        self.email = email
        self.giorni_consegna = giorni_consegna

    def consegna_veloce(self):
        """True se il distributore consegna entro due giorni."""
        return self.giorni_consegna <= 2

    def __str__(self):
        return (
            f"{self.nome} <{self.email}>, consegna "
            f"in {self.giorni_consegna} giorni"
        )


distributori = [
    Distributore("Libri del Nord", "ordini@librinord.example", 2),
    Distributore(
        "Carta e Inchiostro", "info@cartaeinchiostro.example", 5
    ),
]
for distributore in distributori:
    print(distributore)
    if distributore.consegna_veloce():
        print("  consegna veloce")
