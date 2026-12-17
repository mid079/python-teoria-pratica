# assert: se la condizione è vera non succede
# niente, se è falsa il programma si ferma
from decimal import Decimal

totale = Decimal("12.50") + Decimal("9.50")
assert totale == Decimal("22.00")
print("Primo controllo superato")

assert totale == Decimal("21.00"), (
    f"il totale è {totale}, non 21.00"
)
print("Questa riga non viene mai stampata")
