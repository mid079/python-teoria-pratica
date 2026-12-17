# Soluzione 5.2: calcolare la cifra di controllo di un ISBN
def cifra_controllo(dodici):
    """Dalle prime 12 cifre di un ISBN-13 calcola la tredicesima."""
    somma = 0
    for i in range(12):
        cifra = int(dodici[i])
        if i % 2 == 0:
            somma += cifra
        else:
            somma += cifra * 3
    return (10 - somma % 10) % 10


for dodici in ["978880000001", "978880000006", "978880000007"]:
    print(
        f"{dodici} + {cifra_controllo(dodici)} "
        f"= {dodici}{cifra_controllo(dodici)}"
    )
