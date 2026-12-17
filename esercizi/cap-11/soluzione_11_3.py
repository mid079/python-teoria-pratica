# Soluzione 11.3: i generi più venduti, contati con Counter
from collections import Counter

vendite = [
    "romanzo",
    "ragazzi",
    "romanzo",
    "poesia",
    "ragazzi",
    "romanzo",
    "ragazzi",
    "romanzo",
]

for genere, quante in Counter(vendite).most_common():
    print(f"{genere}: {quante}")
