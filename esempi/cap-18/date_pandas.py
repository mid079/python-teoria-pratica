# date_pandas.py: le date in una colonna, e i mesi
import pandas as pd

vendite = pd.DataFrame(
    {
        "data": pd.to_datetime(
            ["2025-11-28", "2025-12-03", "2025-12-15", "2026-01-02"]
        ),
        "copie": [1, 2, 1, 3],
    }
)
# il mese di ogni data
vendite["mese"] = vendite["data"].dt.to_period("M")
print(vendite)
print()
print(vendite.groupby("mese")["copie"].sum())
print(vendite[vendite["data"] >= "2025-12-01"]["copie"].sum())
