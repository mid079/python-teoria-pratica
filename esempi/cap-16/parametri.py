# parametri.py: una ricerca, con i parametri dell'indirizzo
import httpx

parametri = {"title": "coscienza di zeno", "fields": "title,author_name", "limit": 3}
risposta = httpx.get("https://openlibrary.org/search.json", params=parametri)
print(risposta.url)                               # httpx ha costruito l'indirizzo completo

for libro in risposta.json()["docs"]:
    print("-", libro["title"], "/", ", ".join(libro["author_name"]))
