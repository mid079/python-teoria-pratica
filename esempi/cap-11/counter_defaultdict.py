# Counter conta, defaultdict prepara un
# valore iniziale per le chiavi nuove
from collections import Counter, defaultdict

vendite = [
    "Cuore",
    "Myricae",
    "Cuore",
    "I promessi sposi",
    "Cuore",
    "Myricae",
]

conteggio = Counter(vendite)
print(conteggio)
print(conteggio["Cuore"])
print(conteggio.most_common(2))

per_iniziale = defaultdict(list)
for titolo in vendite:
    per_iniziale[titolo[0]].append(titolo)
print(dict(per_iniziale))
