# Due variabili con lo stesso nome,
# una fuori e una dentro la funzione
def prepara_saluto():
    # questa vive solo dentro la funzione
    saluto = "Buone feste da Capoverso"
    print("Dentro:", saluto)


saluto = "Benvenuti da Capoverso"
prepara_saluto()
print("Fuori:", saluto)
