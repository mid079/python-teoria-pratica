# Soluzione 8.3: il consiglio del
# giorno, scelto a caso ma riproducibile
import random

titoli = [
    "I promessi sposi",
    "Il fu Mattia Pascal",
    "Cuore",
    "Myricae",
    "Il piacere",
]

random.seed(17)  # lo stesso seme dà sempre la stessa scelta
print("Il consiglio di oggi:", random.choice(titoli))
