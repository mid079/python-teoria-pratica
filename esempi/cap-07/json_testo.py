# Il formato JSON: dizionari e liste di
# Python trasformati in testo, e ritorno
import json

vendita = {
    "righe": [{"titolo": "Cuore", "prezzo": "9.50"}],
    "pagato": "9.50",
}

testo = json.dumps(vendita)            # dal dizionario al testo
print(testo)
print(type(testo))

di_nuovo = json.loads(testo)           # dal testo al dizionario
print(di_nuovo["righe"][0]["titolo"])
