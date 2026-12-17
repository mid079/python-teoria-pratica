# Stampare un oggetto: senza istruzioni,
# Python mostra solo la classe e un indirizzo
from decimal import Decimal


class Libro:
    def __init__(self, titolo, autore, prezzo, copie):
        self.titolo = titolo
        self.autore = autore
        self.prezzo = prezzo
        self.copie = copie


cuore = Libro("Cuore", "Edmondo De Amicis", Decimal("9.50"), 4)
print(cuore)
