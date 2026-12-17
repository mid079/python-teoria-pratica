# Quando si sa in anticipo quanti libri sono, basta un for
from decimal import Decimal

quanti = int(input("Quanti libri? "))
totale = Decimal("0")

for numero in range(1, quanti + 1):
    prezzo = Decimal(
        input(f"Prezzo del libro {numero}: ").replace(",", ".")
    )
    totale += prezzo

print(f"Totale: {totale} euro")
