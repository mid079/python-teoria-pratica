# Composizione: un catalogo è un oggetto
# fatto di altri oggetti, i libri
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Libro:
    isbn: str
    titolo: str
    prezzo: Decimal
    copie: int = 0


class Catalogo:
    def __init__(self):
        self.libri = {}                  # ISBN -> Libro

    def aggiungi(self, libro):
        self.libri[libro.isbn] = libro

    def cerca(self, parola):
        """I libri il cui titolo contiene la parola cercata."""
        trovati = []
        for libro in self.libri.values():
            if parola.lower() in libro.titolo.lower():
                trovati.append(libro)
        return trovati


catalogo = Catalogo()
catalogo.aggiungi(
    Libro("9788800000017", "I promessi sposi", Decimal("12.50"), 3)
)
catalogo.aggiungi(
    Libro("9788800000062", "Cuore", Decimal("9.50"), 4)
)
catalogo.aggiungi(
    Libro("9788800000086", "Myricae", Decimal("7.50"), 3)
)

for libro in catalogo.cerca("cuore"):
    print(libro)
