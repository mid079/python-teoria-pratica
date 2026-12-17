# Importare un modulo intero: le sue funzioni
# si usano con il nome del modulo davanti
from decimal import Decimal

import strumenti

strumenti.separatore()
print("Totale:", strumenti.euro(Decimal("21.4")))
strumenti.separatore()
