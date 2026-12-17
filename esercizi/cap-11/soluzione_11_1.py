# Soluzione 11.1: dai prezzi scritti come
# testo a una lista di Decimal, con un filtro
from decimal import Decimal

scritti = ["12,50", "9,90", "10,50", "8,90", "13,00"]

prezzi = [Decimal(testo.replace(",", ".")) for testo in scritti]
sopra_dieci = [prezzo for prezzo in prezzi if prezzo > 10]
print(prezzi)
print(sopra_dieci)
