# componi.py: un messaggio con un allegato, guardato da dentro prima di spedirlo
from capoverso.posta import componi_email

messaggio = componi_email("report@capoverso.example", "libraia@capoverso.example",
                          "Prova", "Il report è in allegato.", b"dati di prova", "vendite.xlsx")
for nome, valore in messaggio.items():          # le intestazioni
    print(f"{nome}: {valore}")
print()
for parte in messaggio.iter_parts():             # le parti: il testo e l'allegato
    print(parte.get_content_type(), parte.get_filename())
print(messaggio.get_body().get_content())
