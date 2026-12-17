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
| `figure/` | le figure del libro, divise per capitolo |

## Seguire il libro capitolo per capitolo

Ogni capitolo ha un tag git, da `cap-01` a `cap-21`. Il tag fotografa il repository alla fine di quel capitolo.

```bash
git clone https://github.com/mid079/python-teoria-pratica.git
cd python-teoria-pratica
git checkout cap-05    # il progetto com'è alla fine del capitolo 5
git checkout main      # torna alla versione finale
```

## Requisiti

Python 3.14 o successivo. Il codice è scritto e verificato su Python 3.15 e 3.14.

## Licenza

Il codice è distribuito con licenza MIT (vedi `LICENSE`). I dati di prova, cioè il catalogo, lo storico delle vendite e gli altri file in `capoverso/src/capoverso/dati/` ed `esercizi/`, sono inventati per il libro e sono distribuiti con la stessa licenza.
