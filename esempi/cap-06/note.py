# Scrivere e rileggere un file di testo con pathlib
from pathlib import Path

# il percorso del file, nella cartella corrente
nota = Path("nota.txt")
nota.write_text("Ordinare tre copie di Cuore\n", encoding="utf-8")

print(nota.exists())                     # il file adesso c'è
print(nota.read_text(encoding="utf-8"))
