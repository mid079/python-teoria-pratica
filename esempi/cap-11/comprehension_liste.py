# Le list comprehension: costruire una
# lista nuova da un'altra, in una riga
titoli = [
    "I promessi sposi",
    "Cuore",
    "Myricae",
    "Le avventure di Pinocchio",
]

# Il ciclo che conosciamo
etichette = []
for titolo in titoli:
    etichette.append(titolo.upper())
print(etichette)

# La stessa lista, con una comprehension
etichette = [titolo.upper() for titolo in titoli]
print(etichette)

# Con un filtro: solo i titoli brevi
brevi = [titolo for titolo in titoli if len(titolo) <= 7]
print(brevi)
