# Soluzione 6.3: leggere un CSV salvato da un foglio di calcolo in italiano
import csv
from decimal import Decimal

with open("catalogo_italiano.csv", encoding="utf-8", newline="") as file:
    for dati in csv.DictReader(file, delimiter=";"):     # separatore: punto e virgola
        prezzo = Decimal(dati["prezzo"].replace(",", "."))  # decimali: virgola
        print(f"{dati['titolo']}: {prezzo} euro")
