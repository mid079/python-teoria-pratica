# Soluzione 17.1: il sito di prova con l'elenco di tutti i libri
from fastapi import FastAPI, HTTPException

app = FastAPI()

LIBRI = {
    "9788800000017": "I promessi sposi",
    "9788800000062": "Cuore",
}


@app.get("/libri")
def tutti_i_libri():
    return [
        {"isbn": isbn, "titolo": titolo}
        for isbn, titolo in LIBRI.items()
    ]


@app.get("/libri/{isbn}")
def libro(isbn: str):
    if isbn not in LIBRI:
        raise HTTPException(
            status_code=404, detail="Libro non trovato"
        )
    return {"isbn": isbn, "titolo": LIBRI[isbn]}
