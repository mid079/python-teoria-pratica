# Cercare i libri per titolo, senza badare alle maiuscole
def cerca_titolo(catalogo, parola):
    """Restituisce gli ISBN dei libri il cui
    titolo contiene la parola cercata."""
    trovati = []
    for isbn, scheda in catalogo.items():
        if parola.lower() in scheda["titolo"].lower():
            trovati.append(isbn)
    return trovati


catalogo = {
    "9788800000017": {"titolo": "I promessi sposi"},
    "9788800000024": {"titolo": "Il fu Mattia Pascal"},
    "9788800000048": {"titolo": "Le avventure di Pinocchio"},
}

for parola in ["sposi", "PIN", "il", "Gattopardo"]:
    print(f"{parola}: {cerca_titolo(catalogo, parola)}")
