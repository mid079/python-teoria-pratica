# sorted con key: ordinare secondo il criterio che vogliamo
libri = [
    ("I promessi sposi", 2019, 320),
    ("Cuore", 2022, 206),
    ("Myricae", 2023, 18),
    ("Le avventure di Pinocchio", 2021, 261),
]


def copie_vendute(libro):
    return libro[2]


print(sorted(libri))                                    # per titolo, il primo elemento
print(sorted(libri, key=copie_vendute))                 # per copie, dalla meno venduta
print(sorted(libri, key=copie_vendute, reverse=True))   # per copie, dalla più venduta
print(sorted(libri, key=lambda libro: libro[1]))        # per anno, con una lambda
