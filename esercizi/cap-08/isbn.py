# isbn.py (soluzione 8.2): un modulo che
# si prova da solo quando viene eseguito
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
            somma += cifra
        else:
            somma += cifra * 3
    controllo = (10 - somma % 10) % 10
    return controllo == int(isbn[12])


def main():
    """Una piccola prova del modulo, su alcuni codici noti."""
    for scritto in ["978-88-00000-01-7", "9788800000018"]:
        print(f"{scritto}: {valida_isbn(pulisci_isbn(scritto))}")


if __name__ == "__main__":
    main()
