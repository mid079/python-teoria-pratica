# Soluzione 3.2: l'elenco dei libri da riordinare
catalogo = {
    "9788800000017": {"titolo": "I promessi sposi", "copie": 3},
    "9788800000031": {"titolo": "I Malavoglia", "copie": 0},
    "9788800000055": {"titolo": "La coscienza di Zeno", "copie": 0},
}

da_riordinare = []
for scheda in catalogo.values():
    if scheda["copie"] == 0:
        da_riordinare.append(scheda["titolo"])

if len(da_riordinare) == 0:
    print("Niente da riordinare")
else:
    print(f"Da riordinare ({len(da_riordinare)}):")
    for titolo in da_riordinare:
        print(f"- {titolo}")
