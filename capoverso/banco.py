# banco.py: il carrello di Capoverso, con lo sconto della tessera
from decimal import Decimal, ROUND_HALF_UP

print("Capoverso - cassa")
print("Scrivi i prezzi uno alla volta, poi fine per chiudere.")

totale = Decimal("0")
numero_libri = 0

# Il carrello: si riempie finché non si scrive "fine"
while True:
    testo = input("Prezzo: ")
    if testo == "fine":
        break
    if testo == "":
        continue                       # Invio a vuoto: si torna alla domanda
    prezzo = Decimal(testo.replace(",", "."))
    if prezzo <= 0:
        print("Il prezzo deve essere maggiore di zero")
        continue
    totale += prezzo
    numero_libri += 1

if numero_libri == 0:
    print("Carrello vuoto: nessuno scontrino")
else:
    totale = totale.quantize(Decimal("0.01"))   # sempre due decimali: 22 diventa 22.00
    tessera = input("Il cliente ha la tessera? (s/n) ")
    sconto = Decimal("0.00")
    if tessera == "s":
        # 5% di sconto, arrotondato al centesimo come alla cassa
        sconto = (totale * Decimal("0.05")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    da_pagare = totale - sconto

    # Lo scontrino
    print("-" * 32)
    print(f"Libri: {numero_libri}")
    print(f"Totale: {totale} euro")
    if sconto > 0:
        print(f"Sconto tessera: {sconto} euro")
    print(f"Da pagare: {da_pagare} euro")
    print("-" * 32)
