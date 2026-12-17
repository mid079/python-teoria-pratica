# if, elif, else: tre strade, se ne percorre una sola
from decimal import Decimal

totale = Decimal(input("Totale: ").replace(",", "."))
tessera = input("Il cliente ha la tessera? (s/n) ")

if tessera == "s":
    print("Applica lo sconto del 5%")
elif totale >= 50:
    print(
        "Il cliente non ha la tessera: con "
        "questa spesa conviene proporgliela"
    )
else:
    print("Nessuno sconto")
