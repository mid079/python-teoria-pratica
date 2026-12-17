# Un dizionario di dizionari: per ogni
# ISBN, la scheda completa del libro
from decimal import Decimal

catalogo = {
    "9788800000017": {
        "titolo": "I promessi sposi",
        "autore": "Alessandro Manzoni",
        "prezzo": Decimal("12.50"),
        "copie": 3,
    },
    "9788800000031": {
        "titolo": "I Malavoglia",
        "autore": "Giovanni Verga",
        "prezzo": Decimal("10.50"),
        "copie": 0,
    },
}

# items() restituisce le coppie chiave-valore: qui ISBN e scheda
for isbn, scheda in catalogo.items():
    if scheda["copie"] > 0:
        stato = f"{scheda['copie']} copie"
    else:
        stato = "esaurito"
    print(
        f"{isbn} {scheda['titolo']} ({scheda['autore']}): {stato}"
    )
