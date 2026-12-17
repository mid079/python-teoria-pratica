# Un generatore produce i valori uno alla volta, solo quando servono
def numeri_di_scontrino(primo, quanti):
    numero = primo
    for _ in range(quanti):
        print(f"  (preparo il numero {numero})")
        yield numero
        numero += 1


scontrini = numeri_di_scontrino(101, 3)
print("Il generatore è pronto, ma non ha ancora fatto niente")
for numero in scontrini:
    print(f"Scontrino n. {numero}")
