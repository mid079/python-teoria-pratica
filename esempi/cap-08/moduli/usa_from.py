# Importare solo alcuni nomi: si usano
# direttamente, senza il nome del modulo
from decimal import Decimal

from strumenti import euro, separatore

separatore(10)
print(euro(Decimal("9.5")))
separatore(10)
