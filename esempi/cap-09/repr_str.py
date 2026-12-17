# __repr__ e __str__: come l'oggetto si presenta
# a chi programma e a chi usa il programma
from decimal import Decimal


class Libro:
    def __init__(self, titolo, autore, prezzo, copie):
        self.titolo = titolo
        self.autore = autore
        self.prezzo = prezzo
        self.copie = copie

    def __repr__(self):
        return (
            f"Libro({self.titolo!r}, {self.autore!r}, "
            f"{self.prezzo!r}, {self.copie!r})"
        )

    def __str__(self):
        return f"{self.titolo}, {self.autore}"


cuore = Libro("Cuore", "Edmondo De Amicis", Decimal("9.50"), 4)
print(cuore)                 # print usa __str__
print(repr(cuore))           # repr usa __repr__
print([cuore])               # dentro una lista si vede __repr__
