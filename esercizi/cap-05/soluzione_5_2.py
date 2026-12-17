# Soluzione 5.2: il valore del magazzino, letto dal file CSV
import csv
from decimal import Decimal

valore = Decimal("0.00")
with open("catalogo.csv", encoding="utf-8", newline="") as file:
    for dati in csv.DictReader(file):
        valore += Decimal(dati["prezzo"]) * int(dati["copie"])

print(f"Valore del magazzino: {valore} euro")
