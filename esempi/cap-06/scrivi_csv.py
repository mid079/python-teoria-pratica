# Scrivere un file CSV con DictWriter: un dizionario per ogni riga
import csv

ordine = [
    {"isbn": "9788800000031", "titolo": "I Malavoglia", "copie": 3},
    {
        "isbn": "9788800000055",
        "titolo": "La coscienza di Zeno",
        "copie": 2,
    },
]

with open("ordine.csv", "w", encoding="utf-8", newline="") as file:
    scrittore = csv.DictWriter(
        file, fieldnames=["isbn", "titolo", "copie"]
    )
    scrittore.writeheader()  # la prima riga: i nomi delle colonne
    for voce in ordine:
        scrittore.writerow(voce)  # una riga per ogni dizionario

with open("ordine.csv", encoding="utf-8") as file:
    print(file.read())
