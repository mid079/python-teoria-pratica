# Soluzione 19.3: il file Excel con un foglio in più, i titoli
from pathlib import Path

import pandas as pd

from capoverso.foglio import esporta_excel, sistema_foglio
from capoverso.report import leggi_libri, leggi_vendite, venduto_per
from prova import apri_motore


def esporta_con_titoli(
    vendite: pd.DataFrame, libri: pd.DataFrame, percorso: Path
) -> None:
    esporta_excel(vendite, libri, percorso)
    # mode="a" aggiunge al file che c'è
    # già; il foglio nuovo va in fondo
    with pd.ExcelWriter(
        percorso, engine="openpyxl", mode="a"
    ) as scrittore:
        venduto_per(vendite, "titolo").to_excel(
            scrittore, sheet_name="Titoli"
        )
        sistema_foglio(scrittore.sheets["Titoli"], [28, 10, 14])


if __name__ == "__main__":
    motore = apri_motore()
    esporta_con_titoli(
        leggi_vendite(motore),
        leggi_libri(motore),
        Path("vendite-titoli.xlsx"),
    )
    print("File salvato: vendite-titoli.xlsx")
