# Pulire e verificare un ISBN-13
def pulisci_isbn(testo):
    """Toglie trattini e spazi da un ISBN
    scritto a mano o letto dal lettore."""
    return testo.replace("-", "").replace(" ", "")


def valida_isbn(isbn):
    """Restituisce True se l'ISBN ha 13
    cifre e la cifra di controllo torna."""
    if len(isbn) != 13 or not isbn.isdigit():
        return False
    somma = 0
    for i in range(12):
        cifra = int(isbn[i])
        if i % 2 == 0:
            somma += cifra          # posizioni pari: peso 1
        else:
            somma += cifra * 3      # posizioni dispari: peso 3
    controllo = (10 - somma % 10) % 10
    return controllo == int(isbn[12])


for scritto in [
    "9788800000017",
    "978-88-00000-01-7",
    "9788800000018",
    "97888000000",
    "97888000000AB",
]:
    isbn = pulisci_isbn(scritto)
    print(f"{scritto}: {valida_isbn(isbn)}")
