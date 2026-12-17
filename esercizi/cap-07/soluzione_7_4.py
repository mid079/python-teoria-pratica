# Soluzione 7.4: il riepilogo delle vendite, letto dal file JSON
import json
from decimal import Decimal

try:
    with open("vendite.json", encoding="utf-8") as file:
        vendite = json.load(file)
except FileNotFoundError:
    vendite = []                                 # nessun file: nessuna vendita

libri = 0
incasso = Decimal("0.00")
for vendita in vendite:
    libri += len(vendita["righe"])
    incasso += Decimal(vendita["pagato"])

print(f"Vendite: {len(vendite)}")
print(f"Libri venduti: {libri}")
print(f"Incasso: {incasso} euro")
