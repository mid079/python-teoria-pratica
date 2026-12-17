# Un pacchetto esterno: tabulate stampa
# una lista di righe come una tabella
from tabulate import tabulate

libri = [
    ["I promessi sposi", "Alessandro Manzoni", "12.50"],
    ["Cuore", "Edmondo De Amicis", "9.50"],
    ["Myricae", "Giovanni Pascoli", "7.50"],
]


def main():
    print(
        tabulate(
            libri,
            headers=["Titolo", "Autore", "Prezzo"],
            floatfmt=".2f",
        )
    )


if __name__ == "__main__":
    main()
