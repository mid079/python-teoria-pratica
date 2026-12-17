# leggere_json.py: il corpo della risposta, da JSON a dizionario
import httpx

risposta = httpx.get("https://openlibrary.org/isbn/9788804492948.json", follow_redirects=True)
edizione = risposta.json()                        # il JSON del corpo, già decodificato

print(edizione["title"])
print(edizione["publishers"], edizione["publish_date"], edizione["number_of_pages"])
print(edizione["authors"])

chiave = edizione["authors"][0]["key"]            # l'autore sta in un'altra risorsa
autore = httpx.get(f"https://openlibrary.org{chiave}.json").json()
print(autore["name"])
