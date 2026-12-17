# Soluzione 1.4: prezzo e numero di copie di un solo titolo
from decimal import Decimal

prezzo = Decimal(input("Prezzo del libro: ").replace(",", "."))
copie = int(input("Numero di copie: "))   # int() trasforma il testo in un numero intero

totale = prezzo * copie
print(f"Totale da pagare: {totale} euro")
