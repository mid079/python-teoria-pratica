# Soluzione 18.1: il libro più venduto di ogni mese
from capoverso.report import leggi_vendite
from prova import apri_motore

vendite = leggi_vendite(apri_motore())
vendite["mese"] = vendite["data"].dt.to_period("M")
per_mese_e_titolo = vendite.groupby(["mese", "titolo"])["copie"].sum()
migliori = per_mese_e_titolo.groupby("mese").idxmax()        # per ogni mese, la coppia migliore
for mese, titolo in migliori:
    print(mese, titolo, per_mese_e_titolo[(mese, titolo)])
