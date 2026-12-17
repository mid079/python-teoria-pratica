# Soluzione 6.4: la lista dei libri
# da riordinare, salvata in un file
import csv

da_riordinare = []
with open("catalogo.csv", encoding="utf-8", newline="") as file:
    for dati in csv.DictReader(file):
        if int(dati["copie"]) == 0:
            da_riordinare.append(
                f"{dati['isbn']}  {dati['titolo']}"
            )

with open("riordino.txt", "w", encoding="utf-8") as file:
    for riga in da_riordinare:
        file.write(riga + "\n")

print(
    f"Libri da riordinare: {len(da_riordinare)}, "
    "salvati in riordino.txt"
)
