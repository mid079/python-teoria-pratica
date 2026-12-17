# I modi di apertura: "w" riscrive il file da capo, "a" aggiunge in fondo
with open("cassa.txt", "w", encoding="utf-8") as file:
    file.write("Apertura cassa\n")

with open("cassa.txt", "a", encoding="utf-8") as file:
    file.write("Prima vendita\n")
    file.write("Seconda vendita\n")

with open("cassa.txt", encoding="utf-8") as file:   # senza modo: "r", lettura
    print(file.read())

with open("cassa.txt", "w", encoding="utf-8") as file:
    file.write("Chiusura cassa\n")

with open("cassa.txt", encoding="utf-8") as file:
    print(file.read())
