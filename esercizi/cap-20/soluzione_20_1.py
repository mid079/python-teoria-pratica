# Soluzione 20.1: il listino del catalogo,
# filtrato e ordinato dalla riga di comando
import argparse

from capoverso.banco import FILE_CATALOGO, euro
from capoverso.catalogo import carica_catalogo

parser = argparse.ArgumentParser(
    description="Il listino dei libri di Capoverso."
)
parser.add_argument(
    "--genere", help="solo i libri di questo genere"
)
parser.add_argument(
    "--ordina",
    choices=["titolo", "prezzo"],
    default="titolo",
    help="l'ordine del listino (di solito: per titolo)",
)
opzioni = parser.parse_args()

libri = carica_catalogo(FILE_CATALOGO)
if opzioni.genere:
    libri = [
        libro
        for libro in libri
        if libro.genere.nome == opzioni.genere
    ]
libri.sort(
    key=lambda libro: (
        libro.titolo if opzioni.ordina == "titolo" else libro.prezzo
    )
)
for libro in libri:
    print(f"{libro.titolo:<28}{euro(libro.prezzo):>8}")
