# primo_sito.py: un sito di tre indirizzi, che risponde in JSON
from fastapi import FastAPI, HTTPException

app = FastAPI()

LIBRI = {
    "9788800000017": "I promessi sposi",
    "9788800000062": "Cuore",
}


@app.get("/")                                     # la funzione risponde a GET /
def benvenuto():
    return {"messaggio": "Benvenuti da Capoverso"}


@app.get("/libri/{isbn}")                         # {isbn} è una parte variabile dell'indirizzo
def libro(isbn: str):
    if isbn not in LIBRI:
        raise HTTPException(status_code=404, detail="Libro non trovato")
    return {"isbn": isbn, "titolo": LIBRI[isbn]}


@app.get("/somma")
def somma(a: int, b: int):                        # parametri dopo il ?, convertiti in int
    return {"risultato": a + b}
