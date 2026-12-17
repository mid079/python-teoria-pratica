# Soluzione 8.4: il catalogo CSV stampato
# come tabella, con il pacchetto tabulate
import csv

from tabulate import tabulate


def main():
    righe = []
    with open("catalogo.csv", encoding="utf-8", newline="") as file:
        for dati in csv.DictReader(file):
            righe.append(
                [
                    dati["titolo"],
                    dati["autore"],
                    dati["prezzo"],
                    dati["copie"],
                ]
            )
    print(
        tabulate(
            righe,
            headers=["Titolo", "Autore", "Prezzo", "Copie"],
            disable_numparse=True,
        )
    )


if __name__ == "__main__":
    main()
