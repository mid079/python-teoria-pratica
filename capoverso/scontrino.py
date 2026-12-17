# scontrino.py: il totale di tre libri al banco di Capoverso
from decimal import Decimal

print("Capoverso - cassa")

# input() restituisce testo: replace() trasforma la virgola in punto,
# Decimal() trasforma il testo in un prezzo esatto
primo = Decimal(input("Prezzo del primo libro: ").replace(",", "."))
secondo = Decimal(input("Prezzo del secondo libro: ").replace(",", "."))
terzo = Decimal(input("Prezzo del terzo libro: ").replace(",", "."))

totale = primo + secondo + terzo
print(f"Totale da pagare: {totale} euro")
