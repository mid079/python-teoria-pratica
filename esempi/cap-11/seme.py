# random con un seme: numeri casuali, ma
# sempre gli stessi a ogni esecuzione
import random

random.seed(2025)
print([random.randint(0, 6) for _ in range(8)])
print(random.choices(["Cuore", "Myricae"], weights=[9, 1], k=5))
