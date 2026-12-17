# validazione.py: i dati in arrivo, descritti
# da un modello e controllati da FastAPI
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Richiesta(BaseModel):
    """Una richiesta di prenotazione, come deve arrivare."""

    isbn: str
    nome: str
    copie: int = 1


@app.post("/prenotazioni")
def prenota(richiesta: Richiesta):
    return {
        "ricevuta": f"{richiesta.copie} copia di "
                    f"{richiesta.isbn} per {richiesta.nome}"
    }
