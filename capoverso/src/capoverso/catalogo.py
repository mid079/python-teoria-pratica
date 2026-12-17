"""Il catalogo di Capoverso: gli ISBN, la
ricerca dei libri e il file CSV di partenza."""
import csv
from collections.abc import Iterator
from decimal import Decimal, InvalidOperation
from pathlib import Path

from sqlmodel import Session, col, select

from capoverso.errori import IsbnNonValido, LibroNonTrovato
from capoverso.modelli import (
    Autore,
    Editore,
    Genere,
    Libro,
    in_centesimi,
)


def pulisci_isbn(testo: str) -> str:
    """Toglie trattini e spazi da un ISBN
    scritto a mano o letto dal lettore."""
    return testo.replace("-", "").replace(" ", "")


def valida_isbn(isbn: str) -> bool:
    """Restituisce True se l'ISBN ha 13
    cifre e la cifra di controllo torna."""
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
    """I libri di Capoverso, cercati nel
    database per ISBN o per titolo."""

    def __init__(self, sessione: Session) -> None:
        self.sessione = sessione

    def __len__(self) -> int:
        return len(self.sessione.exec(select(Libro)).all())

    def __contains__(self, isbn: object) -> bool:
        return (
            isinstance(isbn, str)
            and self.sessione.get(Libro, isbn) is not None
        )

    def __iter__(self) -> Iterator[Libro]:
        return iter(
            self.sessione.exec(
                select(Libro).order_by(Libro.titolo)
            ).all()
        )

    def libro(self, testo: str) -> Libro:
        """Il libro con l'ISBN scritto in testo;
        solleva un'eccezione se non va."""
        isbn = pulisci_isbn(testo)
        if not valida_isbn(isbn):
            raise IsbnNonValido(f"ISBN non valido: {testo}")
        libro = self.sessione.get(Libro, isbn)
        if libro is None:
            raise LibroNonTrovato(
                f"l'ISBN {isbn} non è nel catalogo"
            )
        return libro

    def cerca(self, parola: str) -> list[Libro]:
        """I libri il cui titolo contiene la parola
        cercata, senza badare alle maiuscole."""
        domanda = (
            select(Libro)
            .where(col(Libro.titolo).icontains(parola))
            .order_by(Libro.titolo)
        )
        return list(self.sessione.exec(domanda).all())

    def esauriti(self) -> list[Libro]:
        """I libri senza copie in negozio."""
        domanda = (
            select(Libro)
            .where(Libro.copie == 0)
            .order_by(Libro.titolo)
        )
        return list(self.sessione.exec(domanda).all())


def carica_catalogo(percorso: Path) -> list[Libro]:
    """Legge il catalogo dal file CSV; editori, generi
    e autori con lo stesso nome sono condivisi."""
    editori: dict[str, Editore] = {}
    generi: dict[str, Genere] = {}
    autori: dict[str, Autore] = {}
    libri: list[Libro] = []
    numero_riga = 1  # la riga 1 è l'intestazione
    with open(percorso, encoding="utf-8", newline="") as file:
        for dati in csv.DictReader(file):
            numero_riga += 1
            isbn = pulisci_isbn(dati["isbn"])
            if not valida_isbn(isbn):
                raise ValueError(
                    f"riga {numero_riga}: ISBN non valido ({isbn})"
                )
            try:
                prezzo = Decimal(dati["prezzo"])
                copie = int(dati["copie"])
                anno = int(dati["anno"])
            except (InvalidOperation, ValueError) as errore:
                raise ValueError(
                    f"riga {numero_riga}: prezzo, "
                    "copie o anno non validi"
                ) from errore
            # Un oggetto per ogni nome: la seconda
            # volta si riusa quello già creato
            if dati["editore"] not in editori:
                editori[dati["editore"]] = Editore(
                    nome=dati["editore"]
                )
            if dati["genere"] not in generi:
                generi[dati["genere"]] = Genere(nome=dati["genere"])
            autori_del_libro: list[Autore] = []
            # più autori, separati da ;
            for nome in dati["autore"].split(";"):
                nome = nome.strip()
                if nome not in autori:
                    autori[nome] = Autore(nome=nome)
                autori_del_libro.append(autori[nome])
            libri.append(Libro(
                isbn=isbn,
                titolo=dati["titolo"],
                anno=anno,
                prezzo_centesimi=in_centesimi(prezzo),
                copie=copie,
                editore=editori[dati["editore"]],
                genere=generi[dati["genere"]],
                autori=autori_del_libro,
            ))
    return libri
