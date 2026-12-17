# Soluzione 11.2: gli autori in ordine
# di cognome, con sorted e una key
autori = [
    "Alessandro Manzoni",
    "Italo Svevo",
    "Giovanni Verga",
    "Edmondo De Amicis",
    "Carlo Collodi",
]

for autore in sorted(autori, key=lambda nome: nome.split()[-1]):
    print(autore)
