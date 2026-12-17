# Lo sconto della tessera fedeltà: if, elif, else
from decimal import Decimal, ROUND_HALF_UP

totale = Decimal(input("Totale: ").replace(",", "."))
tessera = input("Il cliente ha la tessera? (s/n) ")

if tessera == "s":
    # 5% di sconto, arrotondato al centesimo
    sconto = (totale * Decimal("0.05")).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    totale = totale - sconto
    print(f"Sconto tessera: {sconto} euro")
elif totale >= 50:
    print(
        "Il cliente non ha la tessera: con "
        "questa spesa conviene proporgliela"
    )
else:
    print("Nessuno sconto")

print(f"Da pagare: {totale} euro")
