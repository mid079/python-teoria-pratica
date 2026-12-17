# Un metodo non cambia la stringa: ne restituisce una nuova
testo = "  Cuore  "
testo.strip()
print(f"[{testo}]")  # la stringa originale è rimasta com'era

# per tenere il risultato, lo si mette in una variabile
pulito = testo.strip()
print(f"[{pulito}]")
