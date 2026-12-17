# Arrivano nuove copie: un'etichetta per ciascuna
titolo = input("Titolo: ")
copie = int(input("Copie arrivate: "))

for numero in range(1, copie + 1):   # numero vale 1, 2, ..., copie
    print(f"[{titolo}] copia {numero} di {copie}")
