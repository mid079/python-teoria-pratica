# where_order.py: scegliere le righe e metterle in ordine
from libreria_prova import apri_libreria

connessione = apri_libreria()

print("Sotto i 10 euro, dal più caro:")
cursore = connessione.execute(
    "SELECT titolo, prezzo FROM libri WHERE prezzo < ? ORDER BY prezzo DESC",
    (1000,),                                       # una tupla di un solo valore: serve la virgola
)
for titolo, prezzo in cursore:
    print(f"  {titolo:<28}{prezzo:>6}")

riga = connessione.execute(
    "SELECT titolo, copie FROM libri WHERE isbn = ?", ("9788800000062",)
).fetchone()                                       # una riga sola, o None se non c'è
print(riga)
nessuna = connessione.execute(
    "SELECT titolo FROM libri WHERE isbn = ?", ("9788800000000",)
).fetchone()
print(nessuna)
