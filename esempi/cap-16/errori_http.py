# errori_http.py: quando la risposta non è quella sperata
import httpx

# Un ISBN inventato: Open Library non lo conosce
risposta = httpx.get(
    "https://openlibrary.org/isbn/9788800000017.json",
    follow_redirects=True,
)
print(risposta.status_code, risposta.is_success)

try:
    # trasforma un codice d'errore in eccezione
    risposta.raise_for_status()
except httpx.HTTPStatusError as errore:
    print("Errore HTTP:", errore.response.status_code)

try:
    httpx.get(
        "https://openlibrary.org/isbn/9788804492948.json",
        timeout=0.001,
    )
except httpx.TimeoutException:
    print("Nessuna risposta entro un millesimo di secondo")
