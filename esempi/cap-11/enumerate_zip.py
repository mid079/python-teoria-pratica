# enumerate numera gli elementi; zip cammina su due liste insieme
classifica = [
    "I promessi sposi",
    "Le avventure di Pinocchio",
    "Cuore",
]
copie = [320, 261, 206]

for posizione, titolo in enumerate(classifica, start=1):
    print(posizione, titolo)

for titolo, venduti in zip(classifica, copie):
    print(f"{titolo}: {venduti}")
