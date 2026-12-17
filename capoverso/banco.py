# banco.py: il banco di Capoverso, organizzato in funzioni
from decimal import Decimal, ROUND_HALF_UP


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


# Il catalogo: per ogni ISBN, la scheda del libro (codici inventati ma validi)
catalogo = {
    "9788800000017": {"titolo": "I promessi sposi", "autore": "Alessandro Manzoni",
                      "prezzo": Decimal("12.50"), "copie": 3},
    "9788800000024": {"titolo": "Il fu Mattia Pascal", "autore": "Luigi Pirandello",
                      "prezzo": Decimal("9.90"), "copie": 2},
    "9788800000031": {"titolo": "I Malavoglia", "autore": "Giovanni Verga",
                      "prezzo": Decimal("10.50"), "copie": 0},
    "9788800000048": {"titolo": "Le avventure di Pinocchio", "autore": "Carlo Collodi",
                      "prezzo": Decimal("8.90"), "copie": 5},
    "9788800000055": {"titolo": "La coscienza di Zeno", "autore": "Italo Svevo",
                      "prezzo": Decimal("13.00"), "copie": 1},
}

carrello = []   # le righe dello scontrino: coppie (titolo, prezzo)

print("Capoverso - cassa")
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
