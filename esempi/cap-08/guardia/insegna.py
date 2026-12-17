# insegna.py: un modulo che si può
# importare, ma anche eseguire da solo
def stampa_insegna():
    print("Capoverso")
    print("Libreria indipendente")


def main():
    print("Prova del modulo insegna:")
    stampa_insegna()


# vero solo quando il file viene eseguito direttamente
if __name__ == "__main__":
    main()
