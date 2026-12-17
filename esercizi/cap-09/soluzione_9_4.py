# Soluzione 9.4: un libro con più autori, in una lista
from dataclasses import dataclass, field


@dataclass
class Libro:
    titolo: str
    autori: list[str] = field(default_factory=list)

    def __str__(self):
        if len(self.autori) == 0:
            return f"{self.titolo} (autore sconosciuto)"
        return f"{self.titolo}, di {' e '.join(self.autori)}"


print(
    Libro("Il manuale del libraio", ["Anna Rossi", "Marco Bianchi"])
)
print(Libro("Cuore", ["Edmondo De Amicis"]))
print(Libro("Canti popolari"))
