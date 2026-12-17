# Soluzione 3.3: i generi presenti in negozio
generi_libri = [
    "romanzo",
    "fiaba",
    "romanzo",
    "poesia",
    "romanzo",
    "fiaba",
]

generi = set(generi_libri)
print(f"Generi diversi: {len(generi)}")
# sorted() li mette in ordine alfabetico
for genere in sorted(generi):
    print(f"- {genere}")
