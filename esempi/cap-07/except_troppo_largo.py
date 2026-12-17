# Attenzione: un except troppo largo nasconde
# anche gli errori di programmazione
from decimal import Decimal

testo = "12.50"
try:
    prezzo = Decimal(testo)
    # errore di battitura: prezo invece di prezzo
    print(f"Prezzo: {prezo}")
except Exception:
    print("Il prezzo non è valido")
