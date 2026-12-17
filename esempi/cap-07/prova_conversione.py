# try ed except: se la conversione fallisce,
# il programma rimedia invece di fermarsi
for testo in ["3", "tre", "12"]:
    try:
        copie = int(testo)
        print(f"{testo}: {copie} copie")
    except ValueError:
        print(f"{testo}: non è un numero")
