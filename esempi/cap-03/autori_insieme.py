# Un insieme tiene ogni valore una volta sola
vendite_autori = [
    "Manzoni",
    "Verga",
    "Manzoni",
    "Collodi",
    "Verga",
    "Manzoni",
]

autori = set(vendite_autori)
print(f"Libri venduti: {len(vendite_autori)}")
print(f"Autori diversi: {len(autori)}")
