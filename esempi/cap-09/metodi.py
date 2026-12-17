# I metodi: funzioni che appartengono alla
# classe e lavorano sul singolo oggetto
from decimal import Decimal


class Libro:
    def __init__(self, titolo, autore, prezzo, copie):
        self.titolo = titolo
        self.autore = autore
        self.prezzo = prezzo
        self.copie = copie

    def disponibile(self):
        """True se in negozio c'è almeno una copia."""
        return self.copie > 0

    def vendi(self):
        """Toglie una copia, se c'è; restituisce
        True se la vendita è riuscita."""
        if not self.disponibile():
            return False
        self.copie -= 1
        return True


zeno = Libro(
    "La coscienza di Zeno", "Italo Svevo", Decimal("13.00"), 1
)
print(zeno.vendi(), zeno.copie)
print(zeno.vendi(), zeno.copie)
print(zeno.disponibile())
