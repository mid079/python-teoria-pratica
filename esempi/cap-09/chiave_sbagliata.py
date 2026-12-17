# Con i dizionari, un errore di battitura in una
# chiave si scopre solo quando la riga viene eseguita
from decimal import Decimal

libro = {
    "titolo": "Cuore",
    "autore": "Edmondo De Amicis",
    "prezzo": Decimal("9.50"),
    "copie": 4,
}

print(f"Titolo: {libro['titolo']}")
print(f"Prezzo: {libro['prezo']}")         # prezo invece di prezzo
