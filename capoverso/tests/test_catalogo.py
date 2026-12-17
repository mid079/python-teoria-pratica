"""I test del catalogo: la ricerca dei
libri e il file CSV di partenza."""
from pathlib import Path

import pytest

from capoverso.catalogo import Catalogo, carica_catalogo
from capoverso.errori import IsbnNonValido, LibroNonTrovato


def test_metodi_speciali(catalogo: Catalogo) -> None:
    assert len(catalogo) == 3
    assert "9788800000062" in catalogo
    assert [libro.titolo for libro in catalogo] == [
        "Cuore",
        "I Malavoglia",
        "I promessi sposi",
    ]


def test_libro_accetta_trattini(catalogo: Catalogo) -> None:
    assert catalogo.libro("978-88-00000-06-2").titolo == "Cuore"


def test_libro_con_isbn_sbagliato(catalogo: Catalogo) -> None:
    with pytest.raises(IsbnNonValido):
        catalogo.libro("9788800000063")


def test_libro_che_non_ce(catalogo: Catalogo) -> None:
    with pytest.raises(LibroNonTrovato):
        catalogo.libro("9788800000055")


def test_cerca_senza_badare_alle_maiuscole(
    catalogo: Catalogo,
) -> None:
    assert [libro.titolo for libro in catalogo.cerca("SPOSI")] == [
        "I promessi sposi"
    ]
    assert catalogo.cerca("gattopardo") == []


def test_esauriti(catalogo: Catalogo) -> None:
    assert [libro.titolo for libro in catalogo.esauriti()] == [
        "I Malavoglia"
    ]


def test_libro_con_editore_e_autori(catalogo: Catalogo) -> None:
    assert (
        str(catalogo.libro("9788800000062"))
        == "Cuore, Edmondo De Amicis (Il Ponte, 2022)"
    )


def test_csv_con_nomi_condivisi(tmp_path: Path) -> None:
    percorso = tmp_path / "catalogo.csv"
    percorso.write_text(
        "isbn,titolo,autore,editore,anno,genere,prezzo,copie\n"
        "9788800000031,I Malavoglia,Giovanni "
        "Verga,Il Ponte,2018,romanzo,10.50,0\n"
        "9788800000062,Cuore,Edmondo De "
        "Amicis,Il Ponte,2022,ragazzi,9.50,4\n"
        "9788800000093,Novelle per "
        "l'inverno,Giovanni Verga; Luigi Pirandello,"
        "Edizioni del Borgo,2024,racconti,14.00,2\n",
        encoding="utf-8",
    )
    malavoglia, cuore, novelle = carica_catalogo(percorso)
    # lo stesso oggetto, non due copie
    assert malavoglia.editore is cuore.editore
    assert [autore.nome for autore in novelle.autori] == [
        "Giovanni Verga",
        "Luigi Pirandello",
    ]
    assert novelle.autori[0] is malavoglia.autori[0]


def test_prezzo_sbagliato_nel_file(tmp_path: Path) -> None:
    percorso = tmp_path / "catalogo.csv"
    percorso.write_text(
        "isbn,titolo,autore,editore,anno,genere,prezzo,copie\n"
        "9788800000086,Myricae,Giovanni "
        "Pascoli,Edizioni Lanterna,2023,poesia,7.5O,3\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="riga 2"):
        carica_catalogo(percorso)
