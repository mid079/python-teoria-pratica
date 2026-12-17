# Esercizio 13.2: l'incasso mese per mese, calcolato dal database
from capoverso.banco import euro
from capoverso.database import da_centesimi
from prova import apri_database

connessione = apri_database()
cursore = connessione.execute("""
    SELECT substr(vendite.data, 1, 7) AS mese, SUM(righe.prezzo * righe.copie)
    FROM righe
    JOIN vendite ON righe.vendita_id = vendite.id
    GROUP BY mese
    ORDER BY mese
""")
for mese, centesimi in cursore:
    print(f"{mese}{euro(da_centesimi(centesimi)):>10}")
