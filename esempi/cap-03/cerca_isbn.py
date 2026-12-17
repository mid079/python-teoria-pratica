# Un dizionario associa a ogni ISBN il titolo del libro
catalogo = {
    "9788800000017": "I promessi sposi",
    "9788800000024": "Il fu Mattia Pascal",
    "9788800000048": "Le avventure di Pinocchio",
}

isbn = input("ISBN: ")
if isbn in catalogo:
    print(f"Trovato: {catalogo[isbn]}")
else:
    print("Questo ISBN non è nel catalogo")
