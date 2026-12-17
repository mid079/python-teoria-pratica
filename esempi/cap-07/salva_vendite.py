# Salvare un elenco di vendite in un file JSON e rileggerlo
import json
from decimal import Decimal
from pathlib import Path

vendite = [
    {
        "righe": [{"titolo": "Cuore", "prezzo": "9.50"}],
        "sconto": "0.00",
        "pagato": "9.50",
    },
    {
        "righe": [
            {"titolo": "Myricae", "prezzo": "7.50"},
            {"titolo": "Il piacere", "prezzo": "11.00"},
        ],
        "sconto": "0.93",
        "pagato": "17.57",
    },
]

percorso = Path("vendite.json")
with open(percorso, "w", encoding="utf-8") as file:
    json.dump(vendite, file, ensure_ascii=False, indent=2)

with open(percorso, encoding="utf-8") as file:
    rilette = json.load(file)

incasso = Decimal("0.00")
for vendita in rilette:
    # dal testo di nuovo al Decimal
    incasso += Decimal(vendita["pagato"])
print(f"Vendite: {len(rilette)}, incasso: {incasso} euro")
