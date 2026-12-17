# I percorsi con pathlib: la cartella
# corrente e un percorso costruito a pezzi
from pathlib import Path

print(Path.cwd())  # la cartella da cui è stato avviato il programma
# l'operatore / unisce i pezzi di un percorso
percorso = Path("dati") / "catalogo.csv"
print(percorso)
print(percorso.name)                     # solo il nome del file
print(percorso.suffix)                   # solo l'estensione
