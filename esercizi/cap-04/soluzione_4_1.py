# Soluzione 4.1: quante copie di un libro ci sono in negozio
def copie_in_negozio(catalogo, isbn):
    """Restituisce le copie del libro, oppure
    0 se l'ISBN non è nel catalogo."""
    if isbn in catalogo:
        return catalogo[isbn]["copie"]
    return 0


catalogo = {
    "9788800000017": {"titolo": "I promessi sposi", "copie": 3},
    "9788800000031": {"titolo": "I Malavoglia", "copie": 0},
}
print(copie_in_negozio(catalogo, "9788800000017"))
print(copie_in_negozio(catalogo, "9788800000031"))
print(copie_in_negozio(catalogo, "9788800000099"))
