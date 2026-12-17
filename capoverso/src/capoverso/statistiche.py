"""Le statistiche di Capoverso, calcolate
dallo storico delle vendite."""
import csv
from collections import Counter, defaultdict
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path

from capoverso.banco import euro
from capoverso.catalogo import carica_catalogo
from capoverso.modelli import Libro

CARTELLA_DATI = Path(__file__).parent / "dati"
FILE_CATALOGO = CARTELLA_DATI / "catalogo.csv"
FILE_STORICO = CARTELLA_DATI / "storico.csv"


@dataclass(frozen=True)
class VenditaStorica:
    """Una riga dello storico: in un giorno,
    un certo numero di copie di un libro."""

    data: str  # nella forma AAAA-MM-GG, per esempio 2025-03-14
    isbn: str
    titolo: str
    copie: int
    prezzo: Decimal

    @property
    def mese(self) -> str:
        """Il mese della vendita, nella forma AAAA-MM."""
        return self.data[:7]

    @property
    def importo(self) -> Decimal:
        return self.prezzo * self.copie


def leggi_storico(percorso: Path) -> Iterator[VenditaStorica]:
    """Restituisce le vendite dello storico una
    alla volta, senza tenerle tutte in memoria."""
    with open(percorso, encoding="utf-8", newline="") as file:
        for dati in csv.DictReader(file):
            yield VenditaStorica(
                data=dati["data"],
                isbn=dati["isbn"],
                titolo=dati["titolo"],
                copie=int(dati["copie"]),
                prezzo=Decimal(dati["prezzo"]),
            )


def classifica(
    vendite: Iterable[VenditaStorica], quanti: int = 3
) -> list[tuple[str, int]]:
    """I titoli più venduti, con le
    copie, dal più venduto in giù."""
    copie_per_titolo: Counter[str] = Counter()
    for vendita in vendite:
        copie_per_titolo[vendita.titolo] += vendita.copie
    return copie_per_titolo.most_common(quanti)


def incasso_per_mese(
    vendite: Iterable[VenditaStorica],
) -> dict[str, Decimal]:
    """Un dizionario mese -> incasso, con i mesi in ordine."""
    incassi: defaultdict[str, Decimal] = defaultdict(Decimal)
    for vendita in vendite:
        incassi[vendita.mese] += vendita.importo
    return dict(sorted(incassi.items()))


def libri_fermi(
    catalogo: Iterable[Libro],
    vendite: Iterable[VenditaStorica],
    dal_mese: str,
) -> list[Libro]:
    """I libri del catalogo che non hanno
    venduto niente da dal_mese in poi."""
    venduti = {
        vendita.isbn
        for vendita in vendite
        if vendita.mese >= dal_mese
    }
    fermi = [
        libro for libro in catalogo if libro.isbn not in venduti
    ]
    return sorted(fermi, key=lambda libro: libro.titolo)


def main() -> None:
    """Stampa il riepilogo dell'anno:
    incassi, classifiche e libri fermi."""
    catalogo = carica_catalogo(FILE_CATALOGO)
    vendite = list(leggi_storico(FILE_STORICO))
    mesi = sorted({vendita.mese for vendita in vendite})
    ultimo_mese = mesi[-1]

    print(
        f"Storico: {len(vendite)} vendite, "
        f"da {mesi[0]} a {ultimo_mese}"
    )
    print()
    print("Incasso per mese")
    for mese, incasso in incasso_per_mese(vendite).items():
        print(f"  {mese}  {euro(incasso):>8}")

    print()
    print("I più venduti dell'anno")
    for posizione, (titolo, copie) in enumerate(
        classifica(vendite), start=1
    ):
        print(f"  {posizione}. {titolo} ({copie} copie)")

    del_mese = [
        vendita
        for vendita in vendite
        if vendita.mese == ultimo_mese
    ]
    print()
    print(f"I più venduti di {ultimo_mese}")
    for posizione, (titolo, copie) in enumerate(
        classifica(del_mese), start=1
    ):
        print(f"  {posizione}. {titolo} ({copie} copie)")

    dal_mese = mesi[-3]  # gli ultimi tre mesi dello storico
    print()
    print(f"Libri fermi da {dal_mese}")
    for libro in libri_fermi(catalogo, vendite, dal_mese):
        print(f"  - {libro}")


if __name__ == "__main__":
    main()
