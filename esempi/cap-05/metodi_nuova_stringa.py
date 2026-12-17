# Un metodo non cambia la stringa: ne restituisce una nuova
testo = "  Cuore  "
testo.strip()
print(f"[{testo}]")          # la stringa originale è rimasta com'era

pulito = testo.strip()       # per tenere il risultato, lo si mette in una variabile
print(f"[{pulito}]")
