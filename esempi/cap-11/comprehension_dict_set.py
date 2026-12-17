# Comprehension di dizionari e di insiemi: la stessa idea, con le graffe
libri = [
    ("9788800000017", "I promessi sposi", "romanzo"),
    ("9788800000062", "Cuore", "ragazzi"),
    ("9788800000086", "Myricae", "poesia"),
    ("9788800000048", "Le avventure di Pinocchio", "ragazzi"),
]

titoli = {isbn: titolo for isbn, titolo, genere in libri}         # un dizionario
print(titoli["9788800000062"])

generi = {genere for isbn, titolo, genere in libri}               # un insieme
print(sorted(generi))
