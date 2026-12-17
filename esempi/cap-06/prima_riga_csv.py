# DictReader trasforma ogni riga del CSV in un dizionario: i valori sono tutti testo
import csv

with open("catalogo.csv", encoding="utf-8", newline="") as file:
    for dati in csv.DictReader(file):
        print(dati)
        break                                # ci basta la prima riga
