# Leggere un file CSV: ogni riga diventa un
# dizionario con le chiavi dell'intestazione
import csv

with open("catalogo.csv", encoding="utf-8", newline="") as file:
    for dati in csv.DictReader(file):
        print(
            f"{dati['titolo']} - {dati['prezzo']} "
            f"euro, copie: {dati['copie']}"
        )
