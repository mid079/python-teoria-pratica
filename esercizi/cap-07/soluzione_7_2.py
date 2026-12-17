# Soluzione 7.2: controllare un catalogo
# e segnalare tutte le righe sbagliate
import csv
from decimal import Decimal, InvalidOperation

valide = 0
numero_riga = 1  # la riga 1 è l'intestazione
with open(
    "catalogo_con_errori.csv", encoding="utf-8", newline=""
) as file:
    for dati in csv.DictReader(file):
        numero_riga += 1
        try:
            Decimal(dati["prezzo"])
        except InvalidOperation:
            print(
                f"riga {numero_riga}: prezzo "
                f"non valido ({dati['prezzo']})"
            )
            continue
        try:
            int(dati["copie"])
        except ValueError:
            print(
                f"riga {numero_riga}: copie "
                f"non valide ({dati['copie']})"
            )
            continue
        valide += 1

print(f"Righe valide: {valide}")
