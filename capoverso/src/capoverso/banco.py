"""Il banco di Capoverso: la cassa, lo scontrino e il menu."""
from decimal import Decimal
from pathlib import Path

from capoverso.archivio import carica_vendite, salva_vendite
from capoverso.catalogo import (
    carica_catalogo,
    cerca_titolo,
    pulisci_isbn,
    salva_catalogo,
    valida_isbn,
)
from capoverso.modelli import Vendita, calcola_sconto

# I file dei dati stanno nella cartella dati, accanto ai moduli del pacchetto
CARTELLA_DATI = Path(__file__).parent / "dati"
FILE_CATALOGO = CARTELLA_DATI / "catalogo.csv"
FILE_VENDITE = CARTELLA_DATI / "vendite.json"


def euro(importo):
    """Scrive un importo all'italiana, con due decimali e la virgola."""
    return f"{importo:.2f}".replace(".", ",")


def riga(voce, importo):
    """Una riga di scontrino: la voce a sinistra, l'importo a destra."""
    return f"{voce:<26}{euro(importo):>8}"


def stampa_scontrino(vendita):
    """Stampa le righe dei libri, poi il totale, lo sconto e l'importo da pagare."""
    print("-" * 34)
    for voce in vendita.righe:
        print(riga(voce.titolo, voce.prezzo))
    print("-" * 34)
    print(riga("Totale", vendita.totale))
    if vendita.sconto > 0:
        print(riga("Sconto tessera", -vendita.sconto))
    print(riga("Da pagare", vendita.pagato))
    print("-" * 34)


def nuova_vendita(catalogo):
    """Gestisce una vendita alla cassa e la restituisce."""
    vendita = Vendita()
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
        if not libro.disponibile:
            print(f"{libro.titolo}: esaurito")
            continue
        libro.copie -= 1
        vendita.aggiungi(libro)
        print(f"Aggiunto: {libro.titolo}, {euro(libro.prezzo)} euro")

    if len(vendita.righe) == 0:
        print("Carrello vuoto: nessuno scontrino")
        return vendita
    risposta = input("Il cliente ha la tessera? (s/n) ").strip().lower()
    if risposta in ("s", "si", "sì"):
        vendita.sconto = calcola_sconto(vendita.totale)
    stampa_scontrino(vendita)
    return vendita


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
            vendita = nuova_vendita(catalogo)
            if len(vendita.righe) > 0:
                vendite.append(vendita.come_dizionario())
                salva_vendite(vendite, FILE_VENDITE)
                salva_catalogo(catalogo, FILE_CATALOGO)
        elif scelta == "2":
            parola = input("Parola del titolo: ").strip()
            trovati = cerca_titolo(catalogo, parola)
            if len(trovati) == 0:
                print("Nessun titolo trovato")
            for isbn in trovati:
                libro = catalogo[isbn]
                print(f"{isbn}  {libro}: {libro.copie} copie")
        elif scelta == "3":
            for libro in catalogo.values():
                if not libro.disponibile:
                    print(f"- {libro}")
        elif scelta == "4":
            incasso = Decimal("0.00")
            for registrata in vendite:
                incasso += Decimal(registrata["pagato"])
            print(f"Vendite: {len(vendite)}, incasso: {euro(incasso)} euro")
        elif scelta == "0":
            print("Arrivederci")
            break
        else:
            print("Scelta non valida")


if __name__ == "__main__":
    main()
