# Soluzione 13.2: l'incasso mese per mese, calcolato dal database
from prova import apri_database, euro

connessione = apri_database()
cursore = connessione.execute("""
    SELECT substr(vendite.data, 1, 7) AS mese,
           SUM(righe.prezzo * righe.copie)
    FROM righe
    JOIN vendite ON righe.vendita_id = vendite.id
    GROUP BY mese
    ORDER BY mese
""")
for mese, centesimi in cursore:
    print(f"{mese}{euro(centesimi):>10}")
