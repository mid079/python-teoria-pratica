# Soluzione 19.4: il foglio dei titoli c'è, con un libro per riga, dal più venduto
from pathlib import Path

from openpyxl import load_workbook

from capoverso.report import leggi_libri, leggi_vendite
from prova import apri_motore
from soluzione_19_3 import esporta_con_titoli


def test_foglio_titoli(tmp_path: Path) -> None:
    motore = apri_motore()
    percorso = tmp_path / "vendite.xlsx"
    esporta_con_titoli(leggi_vendite(motore), leggi_libri(motore), percorso)
    cartella = load_workbook(percorso)
    assert cartella.sheetnames[-1] == "Titoli"
    titoli = cartella["Titoli"]
    assert titoli.max_row == 1 + 8                         # l'intestazione e gli otto libri
    assert titoli["A2"].value == "I promessi sposi"
