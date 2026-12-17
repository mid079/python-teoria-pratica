# Gli stessi tre prezzi con Decimal: i centesimi sono esatti
from decimal import Decimal

primo = Decimal("16.90")    # il prezzo si scrive tra virgolette, come un testo
secondo = Decimal("12.90")
terzo = Decimal("9.90")

totale = primo + secondo + terzo
print("Totale:", totale)
