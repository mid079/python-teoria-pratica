# molti_a_molti.py: libri con più autori, autori con più libri
from sqlmodel import (
    Field,
    Relationship,
    Session,
    SQLModel,
    create_engine,
    select,
)


class LibroAutore(SQLModel, table=True):
    """Una riga per ogni coppia libro-autore."""

    libro_isbn: str = Field(
        foreign_key="libro.isbn", primary_key=True
    )
    autore_id: int = Field(
        foreign_key="autore.id", primary_key=True
    )


class Autore(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nome: str
    libri: list["Libro"] = Relationship(
        back_populates="autori", link_model=LibroAutore
    )


class Libro(SQLModel, table=True):
    isbn: str = Field(primary_key=True)
    titolo: str
    autori: list[Autore] = Relationship(
        back_populates="libri", link_model=LibroAutore
    )


motore = create_engine("sqlite://")
SQLModel.metadata.create_all(motore)

with Session(motore) as sessione:
    verga = Autore(nome="Giovanni Verga")
    pirandello = Autore(nome="Luigi Pirandello")
    sessione.add(
        Libro(
            isbn="9788800000031",
            titolo="I Malavoglia",
            autori=[verga],
        )
    )
    sessione.add(
        Libro(
            isbn="9788800000024",
            titolo="Il fu Mattia Pascal",
            autori=[pirandello],
        )
    )
    sessione.add(
        Libro(
            isbn="9788800000093",
            titolo="Novelle per l'inverno",
            autori=[verga, pirandello],
        )
    )
    sessione.commit()

    novelle = sessione.get(Libro, "9788800000093")
    print(
        novelle.titolo,
        "-",
        ", ".join(autore.nome for autore in novelle.autori),
    )
    for libro in verga.libri:
        print("Verga:", libro.titolo)
    collegamenti = sessione.exec(select(LibroAutore)).all()
    print(len(collegamenti), "righe nella tabella di collegamento")
