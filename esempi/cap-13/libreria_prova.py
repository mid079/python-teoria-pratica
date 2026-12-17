# libreria_prova.py: un piccolo database in
# memoria, per provare le interrogazioni
import sqlite3

# Gli otto libri di Capoverso; i prezzi sono in centesimi
LIBRI = [
    (
        "9788800000017",
        "I promessi sposi",
        "Edizioni Lanterna",
        "romanzo",
        1250,
        3,
    ),
    (
        "9788800000024",
        "Il fu Mattia Pascal",
        "Edizioni Lanterna",
        "romanzo",
        990,
        2,
    ),
    (
        "9788800000031",
        "I Malavoglia",
        "Il Ponte",
        "romanzo",
        1050,
        0,
    ),
    (
        "9788800000048",
        "Le avventure di Pinocchio",
        "Il Ponte",
        "ragazzi",
        890,
        5,
    ),
    (
        "9788800000055",
        "La coscienza di Zeno",
        "Edizioni del Borgo",
        "romanzo",
        1300,
        1,
    ),
    ("9788800000062", "Cuore", "Il Ponte", "ragazzi", 950, 4),
    (
        "9788800000079",
        "Il piacere",
        "Edizioni del Borgo",
        "romanzo",
        1100,
        2,
    ),
    (
        "9788800000086",
        "Myricae",
        "Edizioni Lanterna",
        "poesia",
        750,
        3,
    ),
]


def apri_libreria():
    """Crea il database in memoria, con
    la tabella dei libri già piena."""
    connessione = sqlite3.connect(":memory:")
    connessione.execute("""
        CREATE TABLE libri (
            isbn    TEXT PRIMARY KEY,
            titolo  TEXT NOT NULL,
            editore TEXT NOT NULL,
            genere  TEXT NOT NULL,
            prezzo  INTEGER NOT NULL,
            copie   INTEGER NOT NULL
        )
    """)
    # executemany ripete lo stesso INSERT per ogni tupla della lista
    connessione.executemany(
        "INSERT INTO libri VALUES (?, ?, ?, ?, ?, ?)", LIBRI
    )
    connessione.commit()
    return connessione
