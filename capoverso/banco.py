# banco.py: il banco di Capoverso, con il catalogo su file e le vendite salvate
import csv
import json
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

# I file dei dati stanno nella cartella dati, accanto al programma
CARTELLA_DATI = Path(__file__).parent / "dati"
FILE_CATALOGO = CARTELLA_DATI / "catalogo.csv"
FILE_VENDITE = CARTELLA_DATI / "vendite.json"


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


def carica_vendite(percorso):
    """Legge le vendite salvate; se il file non c'è ancora, restituisce una lista vuota."""
    if not percorso.exists():
        return []
    with open(percorso, encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            raise ValueError(f"il file {percorso.name} è danneggiato")


def salva_vendite(vendite, percorso):
    """Scrive tutte le vendite nel file JSON."""
    with open(percorso, "w", encoding="utf-8") as file:
        json.dump(vendite, file, ensure_ascii=False, indent=2)


def registra_vendita(carrello, sconto):
    """Trasforma una vendita in un dizionario pronto per il file JSON."""
    righe = []
    for titolo, prezzo in carrello:
        righe.append({"titolo": titolo, "prezzo": str(prezzo)})
    pagato = totale_carrello(carrello) - sconto
    return {"righe": righe, "sconto": str(sconto), "pagato": str(pagato)}


def nuova_vendita(catalogo):
    """Gestisce una vendita alla cassa e restituisce il carrello e lo sconto."""
    carrello = []
    print("Scrivi gli ISBN uno alla volta, poi fine per chiudere lo scontrino.")
    while True:
        testo = input("ISBN: ").strip()
        if testo == "fine":
            break
        if testo == "":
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
        return carrello, Decimal("0.00")
    risposta = input("Il cliente ha la tessera? (s/n) ").strip().lower()
    if risposta in ("s", "si", "sì"):
        sconto = calcola_sconto(totale_carrello(carrello))
    else:
        sconto = Decimal("0.00")
    stampa_scontrino(carrello, sconto)
    return carrello, sconto


def stampa_menu():
    """Mostra le operazioni disponibili alla cassa."""
    print()
    print("1  Nuova vendita")
    print("2  Cerca un titolo")
    print("3  Libri da riordinare")
    print("4  Riepilogo delle vendite")
    print("0  Esci")


def main():
    """Il programma del banco: carica i dati, poi mostra il menu finché non si esce."""
    try:
        catalogo = carica_catalogo(FILE_CATALOGO)
        vendite = carica_vendite(FILE_VENDITE)
    except FileNotFoundError:
        print(f"Non trovo il file del catalogo: {FILE_CATALOGO}")
        return
    except ValueError as errore:
        print(f"Problema nei dati: {errore}")
        return

    print("Capoverso - cassa")
    print(f"Catalogo caricato: {len(catalogo)} libri, {len(vendite)} vendite registrate")

    while True:
        stampa_menu()
        scelta = input("Scelta: ").strip()
        if scelta == "1":
            carrello, sconto = nuova_vendita(catalogo)
            if len(carrello) > 0:
                vendite.append(registra_vendita(carrello, sconto))
                salva_vendite(vendite, FILE_VENDITE)
                salva_catalogo(catalogo, FILE_CATALOGO)
        elif scelta == "2":
            parola = input("Parola del titolo: ").strip()
            trovati = cerca_titolo(catalogo, parola)
            if len(trovati) == 0:
                print("Nessun titolo trovato")
            for isbn in trovati:
                scheda = catalogo[isbn]
                print(f"{isbn}  {scheda['titolo']} ({scheda['copie']} copie)")
        elif scelta == "3":
            for scheda in catalogo.values():
                if scheda["copie"] == 0:
                    print(f"- {scheda['titolo']} ({scheda['autore']})")
        elif scelta == "4":
            incasso = Decimal("0.00")
            for vendita in vendite:
                incasso += Decimal(vendita["pagato"])
            print(f"Vendite: {len(vendite)}, incasso: {euro(incasso)} euro")
        elif scelta == "0":
            print("Arrivederci")
            break
        else:
            print("Scelta non valida")


main()
