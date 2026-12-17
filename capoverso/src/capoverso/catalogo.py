"""Il catalogo di Capoverso: gli ISBN, la ricerca e il file CSV dei libri."""
import csv
from collections.abc import Iterable, Iterator
from decimal import Decimal, InvalidOperation
from pathlib import Path

from capoverso.errori import IsbnNonValido, LibroNonTrovato
from capoverso.modelli import Libro

# Le colonne del file CSV del catalogo, nell'ordine in cui sono scritte
CAMPI = ["isbn", "titolo", "autore", "editore", "anno", "genere", "prezzo", "copie"]


def pulisci_isbn(testo: str) -> str:
    """Toglie trattini e spazi da un ISBN scritto a mano o letto dal lettore."""
    return testo.replace("-", "").replace(" ", "")


def valida_isbn(isbn: str) -> bool:
    """Restituisce True se l'ISBN ha 13 cifre e la cifra di controllo torna."""
    if len(isbn) != 13 or not isbn.isdigit():
        return False
    somma = 0
    for i in range(12):
        cifra = int(isbn[i])
        if i % 2 == 0:
            somma += cifra          # posizioni pari: peso 1
        else:
            somma += cifra * 3      # posizioni dispari: peso 3
    controllo = (10 - somma % 10) % 10
    return controllo == int(isbn[12])


class Catalogo:
    """L'insieme dei libri di Capoverso, cercati per ISBN o per titolo."""

    def __init__(self, libri: Iterable[Libro]) -> None:
        self.libri: dict[str, Libro] = {}    # il catalogo è fatto di libri: ISBN -> Libro
        for libro in libri:
            self.libri[libro.isbn] = libro

    def __len__(self) -> int:
        return len(self.libri)

    def __contains__(self, isbn: object) -> bool:
        return isbn in self.libri

    def __iter__(self) -> Iterator[Libro]:
        return iter(self.libri.values())

    def libro(self, testo: str) -> Libro:
        """Il libro con l'ISBN scritto in testo; solleva un'eccezione se non va."""
        isbn = pulisci_isbn(testo)
        if not valida_isbn(isbn):
            raise IsbnNonValido(f"ISBN non valido: {testo}")
        if isbn not in self.libri:
            raise LibroNonTrovato(f"l'ISBN {isbn} non è nel catalogo")
        return self.libri[isbn]

    def cerca(self, parola: str) -> list[Libro]:
        """I libri il cui titolo contiene la parola cercata, senza badare alle maiuscole."""
        trovati: list[Libro] = []
        for libro in self.libri.values():
            if parola.lower() in libro.titolo.lower():
                trovati.append(libro)
        return trovati

    def esauriti(self) -> list[Libro]:
        """I libri senza copie in negozio."""
        esauriti: list[Libro] = []
        for libro in self.libri.values():
            if not libro.disponibile:
                esauriti.append(libro)
        return esauriti


def carica_catalogo(percorso: Path) -> Catalogo:
    """Legge il catalogo da un file CSV e restituisce un oggetto Catalogo."""
    libri: list[Libro] = []
    numero_riga = 1                          # la riga 1 è l'intestazione
    with open(percorso, encoding="utf-8", newline="") as file:
        for dati in csv.DictReader(file):
            numero_riga += 1
            isbn = pulisci_isbn(dati["isbn"])
            if not valida_isbn(isbn):
                raise ValueError(f"riga {numero_riga}: ISBN non valido ({isbn})")
            try:
                prezzo = Decimal(dati["prezzo"])
                copie = int(dati["copie"])
                anno = int(dati["anno"])
            except (InvalidOperation, ValueError):
                raise ValueError(f"riga {numero_riga}: prezzo, copie o anno non validi")
            libri.append(Libro(
                isbn=isbn,
                titolo=dati["titolo"],
                autore=dati["autore"],
                editore=dati["editore"],
                anno=anno,
                genere=dati["genere"],
                prezzo=prezzo,
                copie=copie,
            ))
    return Catalogo(libri)


def salva_catalogo(catalogo: Catalogo, percorso: Path) -> None:
    """Riscrive il file CSV del catalogo, con le copie aggiornate."""
    with open(percorso, "w", encoding="utf-8", newline="") as file:
        scrittore = csv.DictWriter(file, fieldnames=CAMPI)
        scrittore.writeheader()
        for libro in catalogo:
            scrittore.writerow({
                "isbn": libro.isbn,
                "titolo": libro.titolo,
                "autore": libro.autore,
                "editore": libro.editore,
                "anno": libro.anno,
                "genere": libro.genere,
                "prezzo": libro.prezzo,
                "copie": libro.copie,
            })
