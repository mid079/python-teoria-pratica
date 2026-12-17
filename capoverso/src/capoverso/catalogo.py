"""Il catalogo di Capoverso: gli ISBN, la ricerca e il file CSV dei libri."""
import csv
from decimal import Decimal, InvalidOperation


def pulisci_isbn(testo):
    """Toglie trattini e spazi da un ISBN scritto a mano o letto dal lettore."""
    return testo.replace("-", "").replace(" ", "")


def valida_isbn(isbn):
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


def cerca_titolo(catalogo, parola):
    """Restituisce gli ISBN dei libri il cui titolo contiene la parola cercata."""
    trovati = []
    for isbn, scheda in catalogo.items():
        if parola.lower() in scheda["titolo"].lower():
            trovati.append(isbn)
    return trovati


def carica_catalogo(percorso):
    """Legge il catalogo da un file CSV e restituisce un dizionario ISBN -> scheda."""
    catalogo = {}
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
            except (InvalidOperation, ValueError):
                raise ValueError(f"riga {numero_riga}: prezzo o copie non validi")
            catalogo[isbn] = {
                "titolo": dati["titolo"],
                "autore": dati["autore"],
                "prezzo": prezzo,
                "copie": copie,
            }
    return catalogo


def salva_catalogo(catalogo, percorso):
    """Riscrive il file CSV del catalogo, con le copie aggiornate."""
    with open(percorso, "w", encoding="utf-8", newline="") as file:
        scrittore = csv.DictWriter(file, fieldnames=["isbn", "titolo", "autore", "prezzo", "copie"])
        scrittore.writeheader()
        for isbn, scheda in catalogo.items():
            scrittore.writerow({
                "isbn": isbn,
                "titolo": scheda["titolo"],
                "autore": scheda["autore"],
                "prezzo": scheda["prezzo"],
                "copie": scheda["copie"],
            })
