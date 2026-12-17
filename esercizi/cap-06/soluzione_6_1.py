# Soluzione 6.1: aggiungere un promemoria in fondo al file
promemoria = input("Nuovo promemoria: ").strip()

with open("promemoria.txt", "a", encoding="utf-8") as file:   # "a": aggiungi in fondo
    file.write(promemoria + "\n")

print("Promemoria salvati:")
with open("promemoria.txt", encoding="utf-8") as file:
    for riga in file:
        print(f"- {riga.strip()}")
