# Soluzione 16.2: i titoli di un autore,
# con la ricerca di Open Library
import httpx

autore = input("Autore: ").strip()
parametri = {
    "author": autore,
    "fields": "title,first_publish_year",
    "limit": 5,
}
risposta = httpx.get(
    "https://openlibrary.org/search.json",
    params=parametri,
    timeout=20,
)
risposta.raise_for_status()
for opera in risposta.json()["docs"]:
    print(opera.get("first_publish_year", "?"), opera["title"])
