# Soluzione 1.2: il valore in magazzino di due titoli
from decimal import Decimal

# prezzo di copertina del primo titolo
prezzo_primo = Decimal("12.50")
copie_primo = 4
prezzo_secondo = Decimal("18.00")
copie_secondo = 2

valore = prezzo_primo * copie_primo + prezzo_secondo * copie_secondo
print(f"Valore in magazzino: {valore} euro")
