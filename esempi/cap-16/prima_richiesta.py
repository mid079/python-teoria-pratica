# prima_richiesta.py: una richiesta a Open Library, e la sua risposta
import httpx

indirizzo = "https://openlibrary.org/isbn/9788804492948.json"

risposta = httpx.get(indirizzo)
print(risposta.status_code)
print(risposta.headers["location"])              # dove ci manda il server

risposta = httpx.get(indirizzo, follow_redirects=True)
print(risposta.status_code)
print(risposta.headers["content-type"])
print(risposta.url)
