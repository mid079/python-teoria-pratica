# json non conosce i Decimal: vanno trasformati in testo prima di salvare
import json
from decimal import Decimal

vendita = {"titolo": "Cuore", "prezzo": Decimal("9.50")}
try:
    print(json.dumps(vendita))
except TypeError as errore:
    print(f"Errore: {errore}")

vendita["prezzo"] = str(vendita["prezzo"])     # il Decimal diventa il testo "9.50"
print(json.dumps(vendita))
