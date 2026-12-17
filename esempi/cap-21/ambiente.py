# ambiente.py: le variabili d'ambiente, e come
# cambiano la configurazione di Capoverso
import os

from capoverso.configurazione import carica_configurazione

print(
    "CAPOVERSO_SITO_AMBIENTE:",
    os.environ.get("CAPOVERSO_SITO_AMBIENTE", "(non impostata)"),
)
# file, file locale e infine l'ambiente
configurazione = carica_configurazione()
print("ambiente del sito:", configurazione["sito"]["ambiente"])
print(
    "porta della posta:",
    configurazione["email"]["porta"],
    type(configurazione["email"]["porta"]),
)
