# fig_15_1.py: la figura 15.1, disegnata con
# matplotlib perché le date restino in scala
from datetime import date

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

INIZIO = date(2026, 11, 28)
GIORNI_PER_RITIRARE = 15
OGGI = date(2026, 12, 17)


def x(giorno):
    """La posizione orizzontale di una data: i
    giorni dall'inizio della linea del tempo."""
    return (giorno - INIZIO).days


fig, ax = plt.subplots(figsize=(16, 9), dpi=110)
ax.set_xlim(-10.5, 30)
ax.set_ylim(-0.6, 6.4)
ax.axis("off")
MONO = "DejaVu Sans Mono"

# La linea del tempo, con le tacche delle date
ax.annotate(
    "",
    xy=(29.8, 1.2),
    xytext=(-10.3, 1.2),
    arrowprops={
        "arrowstyle": "-|>,head_width=0.6,head_length=1.2",
        "lw": 9,
        "color": "black",
    },
)
for giorno, etichetta in [
    (date(2026, 11, 28), "28 nov"),
    (date(2026, 12, 9), "9 dic"),
    (date(2026, 12, 13), "13 dic"),
    (OGGI, "17 dic"),
    (date(2026, 12, 24), "24 dic"),
]:
    lunga = giorno == OGGI
    ax.plot(
        [x(giorno)] * 2,
        [1.2, 0.85 if lunga else 0.95],
        color="black",
        lw=5 if lunga else 4,
        solid_capstyle="butt",
    )
    ax.text(
        x(giorno),
        0.55,
        etichetta,
        ha="center",
        va="center",
        fontsize=24,
        family=MONO,
        fontweight="bold" if lunga else "normal",
    )

# La linea di oggi
ax.plot(
    [x(OGGI)] * 2,
    [1.25, 5.75],
    color="black",
    lw=2.2,
    ls=(0, (5, 4)),
)
ax.text(
    x(OGGI),
    6.05,
    "oggi",
    ha="center",
    va="center",
    fontsize=40,
    family=MONO,
    fontweight="bold",
)


def prenotazione(nome, arrivo, y, grigio):
    """Una riga: il nome, la barra dei giorni per
    ritirare, le frecce di arrivo e scadenza."""
    scadenza = x(arrivo) + GIORNI_PER_RITIRARE
    ax.add_patch(
        FancyBboxPatch(
            (-10.2, y - 0.32),
            8.4,
            0.64,
            boxstyle="round,pad=0,rounding_size=0.25",
            fc="white",
            ec="black",
            lw=2.5,
        )
    )
    ax.text(
        -6.0,
        y,
        nome,
        ha="center",
        va="center",
        fontsize=26,
        family=MONO,
        fontweight="bold",
    )
    ax.add_patch(
        FancyBboxPatch(
            (x(arrivo), y - 0.32),
            GIORNI_PER_RITIRARE,
            0.64,
            boxstyle="round,pad=0,rounding_size=0.25",
            fc=grigio,
            ec="black",
            lw=2.5,
        )
    )
    for posizione, parola in [
        (x(arrivo), "arrivata"),
        (scadenza, "scadenza"),
    ]:
        ax.annotate(
            "",
            xy=(posizione, y + 0.36),
            xytext=(posizione, y + 0.85),
            arrowprops={
                "arrowstyle": "-|>,head_width=0.4,head_length=0.8",
                "lw": 2.2,
                "color": "black",
            },
        )
        ax.text(
            posizione,
            y + 1.05,
            parola,
            ha="center",
            va="center",
            fontsize=24,
        )
    return scadenza


fine_anna = prenotazione(
    "Anna Rossi", date(2026, 11, 28), 4.3, "#9a9a9a"
)
ax.text(
    x(date(2026, 11, 28)) + 7.5,
    4.3,
    "15 giorni per ritirare",
    ha="center",
    va="center",
    fontsize=22,
)
ax.plot(
    [fine_anna, x(OGGI)],
    [4.3, 4.3],
    color="black",
    lw=2.2,
    ls=(0, (5, 4)),
)
ax.plot(x(OGGI), 4.3, marker="X", markersize=26, color="black")
ax.text(
    x(OGGI) + 0.8,
    4.3,
    "liberata",
    ha="left",
    va="center",
    fontsize=26,
)

prenotazione("Giulia Neri", date(2026, 12, 9), 2.45, "#e0e0e0")
ax.text(
    x(date(2026, 12, 9)) + 4.0,
    2.45,
    "15 giorni\nper ritirare",
    ha="center",
    va="center",
    fontsize=20,
    linespacing=1.1,
)
ax.text(
    x(OGGI) + 0.45,
    2.45,
    "✓ ancora valida",
    ha="left",
    va="center",
    fontsize=20,
)

# La formula, in basso
ax.text(
    10.7,
    -0.25,
    "scadenza = arrivo + timedelta(days=15)",
    ha="center",
    va="center",
    fontsize=30,
    family=MONO,
    bbox={
        "boxstyle": "round,pad=0.5,rounding_size=0.6",
        "fc": "white",
        "ec": "black",
        "lw": 2.5,
    },
)

fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
fig.savefig("fig-15-1-scadenze.png", facecolor="white")
