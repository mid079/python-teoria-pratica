# Gli stessi tre prezzi con Decimal: i centesimi sono esatti
from decimal import Decimal      # Decimal non è sempre disponibile: va importato

primo = Decimal("16.90")         # il prezzo si scrive tra virgolette, come testo
secondo = Decimal("12.90")
terzo = Decimal("9.90")

totale = primo + secondo + terzo
print("Totale:", totale)
print("Tre copie del primo:", primo * 3)
