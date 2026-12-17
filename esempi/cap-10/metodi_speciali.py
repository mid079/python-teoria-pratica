# I metodi speciali: len(), in e for
# funzionano anche con le nostre classi
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Libro:
    isbn: str
    titolo: str
    prezzo: Decimal


class Catalogo:
    def __init__(self, libri):
        self.libri = {}
        for libro in libri:
            self.libri[libro.isbn] = libro

    def __len__(self):                   # len(catalogo)
        return len(self.libri)

    def __contains__(self, isbn):        # isbn in catalogo
        return isbn in self.libri

    def __iter__(self):                  # for libro in catalogo
        return iter(self.libri.values())


catalogo = Catalogo([
    Libro("9788800000017", "I promessi sposi", Decimal("12.50")),
    Libro("9788800000062", "Cuore", Decimal("9.50")),
])

print(len(catalogo))
print("9788800000062" in catalogo)
print("9788800000099" in catalogo)
for libro in catalogo:
    print(libro.titolo)
