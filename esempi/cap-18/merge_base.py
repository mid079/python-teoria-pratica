# merge_base.py: due tabelle unite da una colonna comune, come un JOIN
import pandas as pd

libri = pd.DataFrame({"isbn": ["017", "062", "079"],
                      "titolo": ["I promessi sposi", "Cuore", "Il piacere"]})
ultime = pd.DataFrame({"isbn": ["017", "062"],
                       "ultima_vendita": pd.to_datetime(["2025-12-30", "2025-12-31"])})

print(libri.merge(ultime, on="isbn"))              # solo i libri presenti in tutte e due
print()
print(libri.merge(ultime, on="isbn", how="left"))  # tutti i libri, anche senza vendite
