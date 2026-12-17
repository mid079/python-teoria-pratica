# min e max accettano la stessa key di sorted
libri = [
    ("I promessi sposi", 2019, 320),
    ("Cuore", 2022, 206),
    ("Myricae", 2023, 18),
]

print(max(libri, key=lambda libro: libro[2]))      # il più venduto
print(min(libri, key=lambda libro: libro[1]))      # l'edizione più vecchia
