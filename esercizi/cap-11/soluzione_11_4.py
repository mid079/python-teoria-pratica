# Soluzione 11.4: un generatore che restituisce
# solo le righe non vuote di un file
def righe_piene(percorso):
    """Le righe del file, ripulite, saltando quelle vuote."""
    with open(percorso, encoding="utf-8") as file:
        for riga in file:
            riga = riga.strip()
            if riga != "":
                yield riga


for numero, riga in enumerate(
    righe_piene("promemoria.txt"), start=1
):
    print(f"{numero}. {riga}")
