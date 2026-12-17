# Leggere un file riga per riga con with e open()
with open("promemoria.txt", encoding="utf-8") as file:
    for riga in file:
        # strip() toglie l'a capo alla fine della riga
        print(f"- {riga.strip()}")
