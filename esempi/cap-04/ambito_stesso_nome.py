# Due variabili con lo stesso nome, una fuori e una dentro la funzione
def prepara_saluto():
    saluto = "Buone feste da Capoverso"    # questa vive solo dentro la funzione
    print("Dentro:", saluto)


saluto = "Benvenuti da Capoverso"
prepara_saluto()
print("Fuori:", saluto)
