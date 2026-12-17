"""I test del catalogo: la ricerca dei libri e il file CSV."""
from pathlib import Path

import pytest

from capoverso.catalogo import Catalogo, carica_catalogo, salva_catalogo
from capoverso.errori import IsbnNonValido, LibroNonTrovato


def test_metodi_speciali(catalogo: Catalogo) -> None:
    assert len(catalogo) == 3
    assert "9788800000062" in catalogo
    assert [libro.titolo for libro in catalogo] == ["I promessi sposi", "I Malavoglia", "Cuore"]


def test_libro_accetta_trattini(catalogo: Catalogo) -> None:
    assert catalogo.libro("978-88-00000-06-2").titolo == "Cuore"


def test_libro_con_isbn_sbagliato(catalogo: Catalogo) -> None:
    with pytest.raises(IsbnNonValido):
        catalogo.libro("9788800000063")


def test_libro_che_non_ce(catalogo: Catalogo) -> None:
    with pytest.raises(LibroNonTrovato):
        catalogo.libro("9788800000055")


def test_cerca_senza_badare_alle_maiuscole(catalogo: Catalogo) -> None:
    assert [libro.titolo for libro in catalogo.cerca("SPOSI")] == ["I promessi sposi"]
    assert catalogo.cerca("gattopardo") == []


def test_esauriti(catalogo: Catalogo) -> None:
    assert [libro.titolo for libro in catalogo.esauriti()] == ["I Malavoglia"]


def test_salvare_e_ricaricare(catalogo: Catalogo, tmp_path: Path) -> None:
    percorso = tmp_path / "catalogo.csv"
    salva_catalogo(catalogo, percorso)
    ricaricato = carica_catalogo(percorso)
    assert list(ricaricato) == list(catalogo)


def test_prezzo_sbagliato_nel_file(tmp_path: Path) -> None:
    percorso = tmp_path / "catalogo.csv"
    percorso.write_text(
        "isbn,titolo,autore,editore,anno,genere,prezzo,copie\n"
        "9788800000086,Myricae,Giovanni Pascoli,Edizioni Lanterna,2023,poesia,7.5O,3\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="riga 2"):
        carica_catalogo(percorso)
