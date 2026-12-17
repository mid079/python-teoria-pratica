# Una lista conserva più valori in ordine;
# for li passa in rassegna uno alla volta
carrello = [
    "I promessi sposi",
    "Le avventure di Pinocchio",
    "I Malavoglia",
]

print(f"Nel carrello ci sono {len(carrello)} libri:")
for titolo in carrello:
    print(f"- {titolo}")
