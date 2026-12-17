# banco.py: il banco di Capoverso, con il catalogo in un file CSV
import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

# Il catalogo sta nella cartella dati, accanto al programma
CARTELLA_DATI = Path(__file__).parent / "dati"
FILE_CATALOGO = CARTELLA_DATI / "catalogo.csv"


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


def totale_carrello(carrello):
    """La somma dei prezzi di tutte le righe del carrello."""
    totale = Decimal("0.00")
    for titolo, prezzo in carrello:
        totale += prezzo
    return totale


def calcola_sconto(totale, percentuale=Decimal("5")):
    """Lo sconto in euro sul totale, arrotondato al centesimo come alla cassa."""
    sconto = totale * percentuale / 100
    return sconto.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def euro(importo):
    """Scrive un importo all'italiana, con due decimali e la virgola."""
    return f"{importo:.2f}".replace(".", ",")


def riga(voce, importo):
    """Una riga di scontrino: la voce a sinistra, l'importo a destra."""
    return f"{voce:<26}{euro(importo):>8}"


def stampa_scontrino(carrello, sconto):
    """Stampa le righe dei libri, poi il totale, lo sconto e l'importo da pagare."""
    totale = totale_carrello(carrello)
    print("-" * 34)
    for titolo, prezzo in carrello:
        print(riga(titolo, prezzo))
    print("-" * 34)
    print(riga("Totale", totale))
    if sconto > 0:
        print(riga("Sconto tessera", -sconto))
    print(riga("Da pagare", totale - sconto))
    print("-" * 34)


def carica_catalogo(percorso):
    """Legge il catalogo da un file CSV e restituisce un dizionario ISBN -> scheda."""
    catalogo = {}
    with open(percorso, encoding="utf-8", newline="") as file:
        for dati in csv.DictReader(file):
            isbn = pulisci_isbn(dati["isbn"])
            catalogo[isbn] = {
                "titolo": dati["titolo"],
                "autore": dati["autore"],
                "prezzo": Decimal(dati["prezzo"]),     # dal testo al Decimal
                "copie": int(dati["copie"]),           # dal testo al numero intero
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


catalogo = carica_catalogo(FILE_CATALOGO)
carrello = []   # le righe dello scontrino: coppie (titolo, prezzo)

print("Capoverso - cassa")
print(f"Catalogo caricato: {len(catalogo)} libri")
print("Scrivi un ISBN, oppure ? e una parola per cercare un titolo. fine per chiudere.")

while True:
    testo = input("> ").strip()
    if testo == "fine":
        break
    if testo == "":
        continue
    if testo.startswith("?"):
        # Ricerca per titolo: ?sposi cerca i titoli che contengono "sposi"
        trovati = cerca_titolo(catalogo, testo.removeprefix("?").strip())
        if len(trovati) == 0:
            print("Nessun titolo trovato")
        for isbn in trovati:
            print(f"{isbn}  {catalogo[isbn]['titolo']}")
        continue
    isbn = pulisci_isbn(testo)
    if not valida_isbn(isbn):
        print("ISBN non valido: controlla le cifre")
        continue
    if isbn not in catalogo:
        print("Questo ISBN non è nel catalogo")
        continue
    libro = catalogo[isbn]
    if libro["copie"] == 0:
        print(f"{libro['titolo']}: esaurito")
        continue
    libro["copie"] -= 1
    carrello.append((libro["titolo"], libro["prezzo"]))
    print(f"Aggiunto: {libro['titolo']}, {euro(libro['prezzo'])} euro")

if len(carrello) == 0:
    print("Carrello vuoto: nessuno scontrino")
else:
    risposta = input("Il cliente ha la tessera? (s/n) ").strip().lower()
    if risposta in ("s", "si", "sì"):
        sconto = calcola_sconto(totale_carrello(carrello))
    else:
        sconto = Decimal("0.00")
    stampa_scontrino(carrello, sconto)
    salva_catalogo(catalogo, FILE_CATALOGO)      # le copie vendute restano salvate
    print("Catalogo aggiornato")
