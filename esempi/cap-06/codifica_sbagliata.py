# Scrivere in UTF-8 e rileggere con un'altra codifica: le lettere accentate si guastano
from pathlib import Path

nota = Path("citta.txt")
nota.write_text("Consegna in città: lunedì\n", encoding="utf-8")

print(nota.read_text(encoding="utf-8"))      # la stessa codifica: tutto a posto
print(nota.read_text(encoding="cp1252"))     # una codifica diversa: accenti rovinati
