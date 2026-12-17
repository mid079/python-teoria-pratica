# Soluzione 1.3: lo script corretto
from decimal import Decimal

prezzo = Decimal("14.90")  # 1. mancavano le virgolette di chiusura
copie = 2
# 2. testo e Decimal non si sommano con +
print("Totale:", prezzo * copie)
print("Grazie e arrivederci")             # 3. prnt invece di print
