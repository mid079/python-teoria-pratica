# La prima classe: Libro descrive la forma comune di tutti i libri
from decimal import Decimal


class Libro:
    def __init__(self, titolo, autore, prezzo, copie):
        self.titolo = titolo             # ogni libro ha i suoi attributi
        self.autore = autore
        self.prezzo = prezzo
        self.copie = copie


cuore = Libro("Cuore", "Edmondo De Amicis", Decimal("9.50"), 4)
myricae = Libro("Myricae", "Giovanni Pascoli", Decimal("7.50"), 3)

print(cuore.titolo, cuore.prezzo)
print(myricae.titolo, myricae.prezzo)
