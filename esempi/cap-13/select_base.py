# select_base.py: leggere le righe di una tabella
from libreria_prova import apri_libreria

connessione = apri_libreria()
cursore = connessione.execute("SELECT titolo, prezzo FROM libri")
for titolo, prezzo in cursore:                     # ogni riga è una tupla
    print(f"{titolo:<28}{prezzo:>6}")
