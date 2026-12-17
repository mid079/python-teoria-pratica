# Soluzione 1.4: prezzo e numero di copie di un solo titolo
from decimal import Decimal

prezzo = Decimal(input("Prezzo del libro: ").replace(",", "."))
# int() trasforma il testo in un numero intero
copie = int(input("Numero di copie: "))

totale = prezzo * copie
print(f"Totale da pagare: {totale} euro")
