# groupby_base.py: un riassunto per ogni gruppo di righe
import pandas as pd

vendite = pd.DataFrame(
    {
        "titolo": [
            "Cuore",
            "I promessi sposi",
            "Cuore",
            "Myricae",
            "I promessi sposi",
        ],
        "genere": [
            "ragazzi",
            "romanzo",
            "ragazzi",
            "poesia",
            "romanzo",
        ],
        "copie": [1, 2, 1, 1, 1],
    }
)
print(vendite.groupby("genere")["copie"].sum())
print()
riassunto = vendite.groupby("titolo").agg(
    vendite=("copie", "count"), copie=("copie", "sum")
)
print(riassunto.sort_values("copie", ascending=False))
