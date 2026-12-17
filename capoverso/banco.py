# banco.py: il banco di Capoverso, organizzato in funzioni
from decimal import Decimal, ROUND_HALF_UP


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


def stampa_scontrino(carrello, sconto):
    """Stampa le righe dei libri, poi il totale, lo sconto e l'importo da pagare."""
    totale = totale_carrello(carrello)
    print("-" * 32)
    for titolo, prezzo in carrello:
        print(f"{titolo}: {prezzo} euro")
    print("-" * 32)
    print(f"Libri: {len(carrello)}")
    print(f"Totale: {totale} euro")
    if sconto > 0:
        print(f"Sconto tessera: {sconto} euro")
    print(f"Da pagare: {totale - sconto} euro")
    print("-" * 32)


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
print("Scrivi gli ISBN uno alla volta, poi fine per chiudere.")

# Il carrello: si riempie finché non si scrive "fine"
while True:
    isbn = input("ISBN: ")
    if isbn == "fine":
        break
    if isbn == "":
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
    print(f"Aggiunto: {libro['titolo']}, {libro['prezzo']} euro")

if len(carrello) == 0:
    print("Carrello vuoto: nessuno scontrino")
else:
    tessera = input("Il cliente ha la tessera? (s/n) ")
    if tessera == "s":
        sconto = calcola_sconto(totale_carrello(carrello))
    else:
        sconto = Decimal("0.00")
    stampa_scontrino(carrello, sconto)
