# Soluzione 2.3: l'incasso medio della giornata
from decimal import Decimal, ROUND_HALF_UP

incasso = Decimal("0")
scontrini = 0

while True:
    testo = input("Importo dello scontrino (fine per chiudere): ")
    if testo == "fine":
        break
    incasso += Decimal(testo.replace(",", "."))
    scontrini += 1

if scontrini == 0:
    print("Nessuno scontrino oggi")
else:
    media = (incasso / scontrini).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    print(
        f"Scontrini: {scontrini}, incasso: "
        f"{incasso} euro, media: {media} euro"
    )
