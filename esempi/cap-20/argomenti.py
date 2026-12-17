# argomenti.py: un programma che legge le sue opzioni dalla riga di comando
import argparse

parser = argparse.ArgumentParser(description="Saluta qualcuno, una o più volte.")
parser.add_argument("nome", help="chi salutare")                       # obbligatorio
parser.add_argument("--volte", type=int, default=1, help="quante volte (di solito: una)")
parser.add_argument("--forte", action="store_true", help="saluta in maiuscolo")
opzioni = parser.parse_args()                    # legge sys.argv, o si ferma con un errore

saluto = f"Ciao, {opzioni.nome}!"
if opzioni.forte:
    saluto = saluto.upper()
for _ in range(opzioni.volte):
    print(saluto)
