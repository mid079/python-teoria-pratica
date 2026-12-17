# Soluzione 2.1: lo stato della giacenza di un libro
copie = int(input("Copie in negozio: "))

if copie < 0:
    print("Valore non valido")          # il controllo dei casi impossibili va per primo
elif copie == 0:
    print("Esaurito")
elif copie <= 2:
    print("In esaurimento: da riordinare")
else:
    print("Disponibile")
