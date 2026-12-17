"""Un anno di vendite simulate, per
provare le statistiche di Capoverso."""
import csv
import random
from pathlib import Path

from capoverso.catalogo import carica_catalogo

CARTELLA_DATI = Path(__file__).parent / "dati"
FILE_CATALOGO = CARTELLA_DATI / "catalogo.csv"
FILE_STORICO = CARTELLA_DATI / "storico.csv"

ANNO = 2025
GIORNI_DEL_MESE = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

# Quanto vende ogni libro: più alto il peso, più spesso viene scelto
PESI = {
    "9788800000017": 9,      # I promessi sposi
    "9788800000024": 5,      # Il fu Mattia Pascal
    "9788800000031": 4,      # I Malavoglia
    "9788800000048": 8,      # Le avventure di Pinocchio
    "9788800000055": 3,      # La coscienza di Zeno
    "9788800000062": 7,      # Cuore
    "9788800000079": 2,      # Il piacere
    "9788800000086": 2,      # Myricae
}

# Alcuni libri smettono di vendere:
# dopo questo mese non compaiono più
ULTIMO_MESE = {
    "9788800000079": 6,      # Il piacere: fermo da luglio
    "9788800000086": 4,      # Myricae: fermo da maggio
}


def genera_vendite(seme: int = 2025) -> list[tuple[str, str, int]]:
    """Genera le righe di un anno di vendite; lo
    stesso seme dà sempre le stesse righe."""
    random.seed(seme)
    isbn_possibili = list(PESI.keys())
    pesi = list(PESI.values())
    righe: list[tuple[str, str, int]] = []
    for mese in range(1, 13):
        for giorno in range(1, GIORNI_DEL_MESE[mese - 1] + 1):
            # da 0 a 6 vendite al giorno
            for _ in range(random.randint(0, 6)):
                isbn = random.choices(
                    isbn_possibili, weights=pesi
                )[0]
                if mese > ULTIMO_MESE.get(isbn, 12):
                    continue
                # di solito una copia, a volte due
                copie = random.choice([1, 1, 1, 2])
                righe.append(
                    (f"{ANNO}-{mese:02d}-{giorno:02d}", isbn, copie)
                )
    return righe


def main() -> None:
    """Scrive il file dello storico, con
    titolo e prezzo presi dal catalogo."""
    catalogo = {
        libro.isbn: libro
        for libro in carica_catalogo(FILE_CATALOGO)
    }
    righe = genera_vendite()
    with open(
        FILE_STORICO, "w", encoding="utf-8", newline=""
    ) as file:
        scrittore = csv.writer(file)
        scrittore.writerow(
            ["data", "isbn", "titolo", "copie", "prezzo"]
        )
        for data, isbn, copie in righe:
            libro = catalogo[isbn]
            scrittore.writerow(
                [data, isbn, libro.titolo, copie, libro.prezzo]
            )
    print(
        f"Storico scritto: {len(righe)} "
        f"vendite in {FILE_STORICO.name}"
    )


if __name__ == "__main__":
    main()
