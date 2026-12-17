# Soluzione 16.1: le pagine di un'edizione, da Open Library
import httpx

isbn = input("ISBN: ").strip()
risposta = httpx.get(
    f"https://openlibrary.org/isbn/{isbn}.json",
    follow_redirects=True,
)
if risposta.status_code == 404:
    print("Open Library non conosce questo ISBN")
else:
    edizione = risposta.json()
    # non tutte le schede hanno le pagine
    pagine = edizione.get("number_of_pages")
    if pagine is None:
        print(f"{edizione['title']}: numero di pagine sconosciuto")
    else:
        print(f"{edizione['title']}: {pagine} pagine")
