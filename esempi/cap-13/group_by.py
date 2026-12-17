# group_by.py: contare e sommare, per gruppi di righe
from libreria_prova import apri_libreria

connessione = apri_libreria()

# Una funzione di aggregazione riassume
# tutte le righe in un valore solo
print(
    connessione.execute(
        "SELECT COUNT(*), SUM(copie) FROM libri"
    ).fetchone()
)

# Con GROUP BY, un riassunto per ogni genere
cursore = connessione.execute("""
    SELECT genere, COUNT(*), SUM(copie)
    FROM libri
    GROUP BY genere
    ORDER BY genere
""")
for genere, titoli, copie in cursore:
    print(f"{genere:<10}{titoli:>3} titoli{copie:>4} copie")
