# Soluzione 10.2: un Enum per i generi,
# e il conteggio dei libri per genere
from enum import Enum


class Genere(Enum):
    ROMANZO = "romanzo"
    POESIA = "poesia"
    RAGAZZI = "ragazzi"


libri = [
    ("I promessi sposi", Genere.ROMANZO),
    ("Myricae", Genere.POESIA),
    ("Cuore", Genere.RAGAZZI),
    ("Il piacere", Genere.ROMANZO),
    ("Le avventure di Pinocchio", Genere.RAGAZZI),
]

for genere in Genere:
    conteggio = 0
    for titolo, genere_libro in libri:
        if genere_libro == genere:
            conteggio += 1
    print(f"{genere.value}: {conteggio}")
