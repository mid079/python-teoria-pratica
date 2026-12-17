# Soluzione 17.2: il prezzo con la tessera, calcolato dal sito
from decimal import Decimal

from fastapi import FastAPI

from capoverso.modelli import calcola_sconto

app = FastAPI()


@app.get("/prezzo-tessera")
# FastAPI converte il testo in Decimal
def prezzo_tessera(prezzo: Decimal):
    sconto = calcola_sconto(prezzo)
    # i prezzi viaggiano come testi, come nel file
    # JSON del capitolo 7: così restano esatti
    return {
        "prezzo": str(prezzo),
        "sconto": str(sconto),
        "da_pagare": str(prezzo - sconto),
    }
