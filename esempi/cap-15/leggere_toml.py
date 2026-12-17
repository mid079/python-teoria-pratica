# leggere_toml.py: la configurazione da un file TOML
import tomllib
from pathlib import Path

percorso = Path(__file__).parent / "config.toml"
# tomllib vuole il file in binario
with open(percorso, "rb") as file:
    configurazione = tomllib.load(file)

print(configurazione)
print(configurazione["negozio"]["giorni_per_ritirare"] + 1)
