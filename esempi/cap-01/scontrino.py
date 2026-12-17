# scontrino.py: il totale di tre libri al banco di Capoverso
from decimal import Decimal

print("Capoverso - cassa")

# Ogni prezzo: input() lo chiede, replace() sistema la virgola,
# Decimal() lo trasforma in un numero esatto
primo = Decimal(input("Prezzo del primo libro: ").replace(",", "."))
secondo = Decimal(
    input("Prezzo del secondo libro: ").replace(",", ".")
)
terzo = Decimal(input("Prezzo del terzo libro: ").replace(",", "."))

totale = primo + secondo + terzo
print(f"Totale da pagare: {totale} euro")
