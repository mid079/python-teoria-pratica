# Soluzione 4.3: quanti titoli sono disponibili in negozio
def titoli_disponibili(catalogo):
    """Conta i libri del catalogo che hanno almeno una copia."""
    conteggio = 0
    for scheda in catalogo.values():
        if scheda["copie"] > 0:
            conteggio += 1
    return conteggio


catalogo = {
    "9788800000017": {"titolo": "I promessi sposi", "copie": 3},
    "9788800000024": {"titolo": "Il fu Mattia Pascal", "copie": 2},
    "9788800000031": {"titolo": "I Malavoglia", "copie": 0},
}
print("Titoli disponibili:", titoli_disponibili(catalogo))
