# Soluzione 13.1: i libri di un genere,
# dal più vecchio al più recente
from prova import apri_database

connessione = apri_database()
genere = input("Genere: ").strip()
cursore = connessione.execute(
    "SELECT titolo, anno FROM libri WHERE genere = ? ORDER BY anno",
    (genere,),
)
trovati = cursore.fetchall()
if len(trovati) == 0:
    print("Nessun libro di questo genere")
for titolo, anno in trovati:
    print(f"{anno}  {titolo}")
