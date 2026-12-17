"""Il comando esporta: i grafici dell'anno
e il file Excel, nella cartella report."""
from pathlib import Path

import matplotlib.style

from capoverso.banco import FILE_DATABASE
from capoverso.database import crea_motore
from capoverso.foglio import esporta_excel
from capoverso.grafici import (
    FILE_STILE,
    grafico_classifica,
    grafico_generi,
    grafico_incasso,
)
from capoverso.report import (
    leggi_libri,
    leggi_vendite,
    venduto_per_mese,
)

# nella cartella da cui si lancia il comando
CARTELLA_REPORT = Path("report")


def main() -> None:
    """Disegna i tre grafici e scrive il file
    Excel dell'ultimo anno con vendite."""
    motore = crea_motore(f"sqlite:///{FILE_DATABASE}")
    vendite = leggi_vendite(motore)
    if vendite.empty:
        print("Nel database non ci sono ancora vendite.")
        return
    anno = vendite["data"].max().year
    dell_anno = vendite[vendite["data"].dt.year == anno]
    CARTELLA_REPORT.mkdir(exist_ok=True)
    matplotlib.style.use(FILE_STILE)
    grafici = {
        "incasso.png": grafico_incasso(
            venduto_per_mese(dell_anno), anno
        ),
        "generi.png": grafico_generi(dell_anno),
        "classifica.png": grafico_classifica(dell_anno),
    }
    for nome, figura in grafici.items():
        figura.savefig(CARTELLA_REPORT / nome)
        print(f"Grafico salvato: {CARTELLA_REPORT / nome}")
    file_excel = CARTELLA_REPORT / f"vendite-{anno}.xlsx"
    esporta_excel(dell_anno, leggi_libri(motore), file_excel)
    print(f"File Excel salvato: {file_excel}")
