# banco.py: il carrello di Capoverso, con lo sconto della tessera
from decimal import Decimal, ROUND_HALF_UP

LARGHEZZA = 32   # larghezza dello scontrino, in caratteri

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
        continue
    prezzo = Decimal(testo.replace(",", "."))
    if prezzo <= 0:
        print("Il prezzo deve essere maggiore di zero")
        continue
    totale += prezzo
    numero_libri += 1

if numero_libri == 0:
    print("Carrello vuoto: nessuno scontrino")
else:
    tessera = input("Tessera fedeltà? (s/n) ")
    sconto = Decimal("0.00")
    if tessera == "s":
        # 5% di sconto, arrotondato al centesimo come alla cassa
        sconto = (totale * Decimal("0.05")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    da_pagare = totale - sconto

    # Lo scontrino: voci a sinistra (<), importi a destra (>) con due decimali (.2f)
    print("-" * LARGHEZZA)
    print(f"{'Libri':<20}{numero_libri:>12}")
    print(f"{'Totale':<20}{totale:>12.2f}")
    if sconto > 0:
        print(f"{'Sconto tessera 5%':<20}{-sconto:>12.2f}")
    print(f"{'Da pagare':<20}{da_pagare:>12.2f}")
    print("-" * LARGHEZZA)
