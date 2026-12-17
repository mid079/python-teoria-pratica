"""Il file Excel per il commercialista:
le tabelle del report, una per foglio."""
from io import BytesIO
from pathlib import Path

import pandas as pd
from openpyxl.worksheet.worksheet import Worksheet

from capoverso.calendario import MESI
from capoverso.report import (
    libri_fermi,
    venduto_per,
    venduto_per_mese,
)

# le migliaia con il separatore, due decimali, il simbolo
FORMATO_EURO = '#,##0.00 "€"'
FORMATO_DATA = "DD/MM/YYYY"


def sistema_foglio(foglio: Worksheet, larghezze: list[int]) -> None:
    """Larghezza delle colonne, intestazione
    bloccata, euro e date nel formato giusto."""
    # anche meno di sei colonne
    for colonna, larghezza in zip(
        "ABCDEF", larghezze, strict=False
    ):
        foglio.column_dimensions[colonna].width = larghezza
    # la prima riga resta ferma scorrendo
    foglio.freeze_panes = "A2"
    intestazioni = [cella.value for cella in foglio[1]]
    for numero, nome in enumerate(intestazioni, start=1):
        formato = {
            "incasso": FORMATO_EURO,
            "ultima vendita": FORMATO_DATA,
        }.get(str(nome))
        if formato is None:
            continue
        for (cella,) in foglio.iter_rows(
            min_row=2, min_col=numero, max_col=numero
        ):
            cella.number_format = formato


def esporta_excel(
    vendite: pd.DataFrame, libri: pd.DataFrame, percorso: Path
) -> None:
    """Scrive il file Excel con quattro fogli:
    mesi, editori, generi e libri fermi."""
    per_mese = venduto_per_mese(vendite)
    per_mese.index = [
        f"{MESI[mese.month - 1]} {mese.year}"
        for mese in per_mese.index
    ]
    ultimo = vendite["data"].max().to_period("M")
    fermi = libri_fermi(
        libri, vendite, (ultimo - 2).start_time.date()
    )
    fermi = fermi.rename(
        columns={"ultima_vendita": "ultima vendita"}
    )
    with pd.ExcelWriter(percorso, engine="openpyxl") as scrittore:
        per_mese.to_excel(
            scrittore, sheet_name="Mesi", index_label="mese"
        )
        venduto_per(vendite, "editore").to_excel(
            scrittore, sheet_name="Editori"
        )
        venduto_per(vendite, "genere").to_excel(
            scrittore, sheet_name="Generi"
        )
        fermi.to_excel(
            scrittore, sheet_name="Libri fermi", index=False
        )
        sistema_foglio(scrittore.sheets["Mesi"], [18, 10, 14])
        sistema_foglio(scrittore.sheets["Editori"], [22, 10, 14])
        sistema_foglio(scrittore.sheets["Generi"], [14, 10, 14])
        sistema_foglio(
            scrittore.sheets["Libri fermi"], [26, 22, 10, 16]
        )


def allegato_excel(vendite: pd.DataFrame) -> bytes:
    """Le righe vendute in un file Excel tenuto in
    memoria, pronto da allegare a un messaggio."""
    righe = vendite[
        ["data", "titolo", "editore", "genere", "copie"]
    ].assign(incasso=vendite["centesimi"] / 100)
    memoria = BytesIO()  # un file che sta in memoria, non sul disco
    with pd.ExcelWriter(
        memoria, engine="openpyxl", datetime_format="DD/MM/YYYY"
    ) as scrittore:
        righe.to_excel(scrittore, sheet_name="Vendite", index=False)
        sistema_foglio(
            scrittore.sheets["Vendite"], [12, 26, 20, 10, 8, 12]
        )
    return memoria.getvalue()
