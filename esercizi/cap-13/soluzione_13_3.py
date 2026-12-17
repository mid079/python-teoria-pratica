# Esercizio 13.3: copie vendute e incasso per editore
from capoverso.banco import euro
from capoverso.database import da_centesimi
from prova import apri_database

connessione = apri_database()
cursore = connessione.execute("""
    SELECT libri.editore, SUM(righe.copie), SUM(righe.prezzo * righe.copie) AS incasso
    FROM righe
    JOIN libri ON righe.isbn = libri.isbn
    GROUP BY libri.editore
    ORDER BY incasso DESC
""")
for editore, copie, centesimi in cursore:
    print(f"{editore:<20}{copie:>5} copie{euro(da_centesimi(centesimi)):>10}")
