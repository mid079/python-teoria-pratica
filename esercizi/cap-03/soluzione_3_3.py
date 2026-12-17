# Soluzione 3.3: i generi presenti in negozio
generi_libri = ["romanzo", "fiaba", "romanzo", "poesia", "romanzo", "fiaba"]

generi = set(generi_libri)
print(f"Generi diversi: {len(generi)}")
for genere in sorted(generi):              # sorted() li mette in ordine alfabetico
    print(f"- {genere}")
