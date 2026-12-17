# Soluzione 3.4: un carrello che permette di togliere l'ultimo libro
carrello = []

while True:
    titolo = input(
        "Titolo (togli per annullare l'ultimo, fine per chiudere): "
    )
    if titolo == "fine":
        break
    if titolo == "togli":
        if len(carrello) == 0:
            print("Il carrello è già vuoto")
        else:
            # pop() toglie l'ultimo elemento e lo restituisce
            tolto = carrello.pop()
            print(f"Tolto: {tolto}")
        continue
    if titolo == "":
        continue
    carrello.append(titolo)

print(f"Nel carrello: {carrello}")
