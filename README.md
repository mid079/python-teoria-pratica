# Python. Teoria e pratica della programmazione

*Dalle prime righe di codice a un'applicazione web completa*

Codice, dati, figure ed esercizi del libro di **Michele di Nuzzo**.

Nel libro si costruisce, capitolo dopo capitolo, il programma di **Capoverso**, una piccola libreria indipendente inventata. Il programma nasce come uno script di poche righe che calcola il totale di uno scontrino. Alla fine è un sito online, con database, test e report automatici.

## Come è organizzato il repository

| Cartella | Contenuto |
| --- | --- |
| `capoverso/` | il programma della libreria, nello stato raggiunto alla fine del capitolo |
| `esempi/` | gli esempi del testo che non fanno parte del progetto, divisi per capitolo |
| `esercizi/` | testi e soluzioni degli esercizi di fine capitolo |
| `figure/` | le figure del libro, divise per capitolo, e i QR code dei laboratori |

## Seguire il libro capitolo per capitolo

Ogni capitolo ha un tag git, da `cap-01` a `cap-21`. Il tag fotografa il repository alla fine di quel capitolo.

```bash
git clone https://github.com/mid079/python-teoria-pratica.git
cd python-teoria-pratica
git checkout cap-05    # il progetto com'è alla fine del capitolo 5
git checkout main      # torna alla versione finale
```

## Laboratori online

Ogni capitolo ha un laboratorio sul sito dell'autore, nella serie «Dentro Capoverso»: il programma del capitolo gira nel browser, con Python vero, e si cambia e si esegue senza installare niente. I QR code stampati nel libro sono in `figure/laboratori/`.

| Cap. | Laboratorio | Indirizzo |
| --- | --- | --- |
| 1 | Il primo scontrino | [micheledinuzzo.it/py/01](https://micheledinuzzo.it/py/01) |
| 2 | Lo sconto della tessera | [micheledinuzzo.it/py/02](https://micheledinuzzo.it/py/02) |
| 3 | Il catalogo in un dizionario | [micheledinuzzo.it/py/03](https://micheledinuzzo.it/py/03) |
| 4 | Il banco a funzioni | [micheledinuzzo.it/py/04](https://micheledinuzzo.it/py/04) |
| 5 | La cifra di controllo | [micheledinuzzo.it/py/05](https://micheledinuzzo.it/py/05) |
| 6 | Il catalogo su file | [micheledinuzzo.it/py/06](https://micheledinuzzo.it/py/06) |
| 7 | Gli imprevisti | [micheledinuzzo.it/py/07](https://micheledinuzzo.it/py/07) |
| 8 | Moduli e pacchetti | [micheledinuzzo.it/py/08](https://micheledinuzzo.it/py/08) |
| 9 | Classi e dataclass | [micheledinuzzo.it/py/09](https://micheledinuzzo.it/py/09) |
| 10 | Gli stati di una prenotazione | [micheledinuzzo.it/py/10](https://micheledinuzzo.it/py/10) |
| 11 | Un anno di vendite | [micheledinuzzo.it/py/11](https://micheledinuzzo.it/py/11) |
| 12 | I test | [micheledinuzzo.it/py/12](https://micheledinuzzo.it/py/12) |
| 13 | Un database tutto o niente | [micheledinuzzo.it/py/13](https://micheledinuzzo.it/py/13) |
| 14 | Classi che diventano tabelle | [micheledinuzzo.it/py/14](https://micheledinuzzo.it/py/14) |
| 15 | Le date della libreria | [micheledinuzzo.it/py/15](https://micheledinuzzo.it/py/15) |
| 16 | La scheda di un libro | [micheledinuzzo.it/py/16](https://micheledinuzzo.it/py/16) |
| 17 | Le pagine del sito | [micheledinuzzo.it/py/17](https://micheledinuzzo.it/py/17) |
| 18 | I conti di fine mese | [micheledinuzzo.it/py/18](https://micheledinuzzo.it/py/18) |
| 19 | Vedere i numeri | [micheledinuzzo.it/py/19](https://micheledinuzzo.it/py/19) |
| 20 | Il report del lunedì | [micheledinuzzo.it/py/20](https://micheledinuzzo.it/py/20) |
| 21 | Sviluppo e produzione | [micheledinuzzo.it/py/21](https://micheledinuzzo.it/py/21) |

## Requisiti

Python 3.14 o successivo. Il codice è scritto e verificato su Python 3.15 e 3.14.

## Licenza

Il codice è distribuito con licenza MIT (vedi `LICENSE`). I dati di prova, cioè il catalogo, lo storico delle vendite e gli altri file in `capoverso/src/capoverso/dati/` ed `esercizi/`, sono inventati per il libro e sono distribuiti con la stessa licenza.
