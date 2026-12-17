# relazioni.py: un editore e i suoi
# libri, collegati da una chiave esterna
from sqlmodel import (
    Field,
    Relationship,
    Session,
    SQLModel,
    create_engine,
)


class Editore(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nome: str
    libri: list["Libro"] = Relationship(back_populates="editore")


class Libro(SQLModel, table=True):
    isbn: str = Field(primary_key=True)
    titolo: str
    editore_id: int | None = Field(
        default=None, foreign_key="editore.id"
    )
    editore: Editore | None = Relationship(back_populates="libri")


motore = create_engine("sqlite://")
SQLModel.metadata.create_all(motore)

with Session(motore) as sessione:
    ponte = Editore(nome="Il Ponte")
    sessione.add(
        Libro(
            isbn="9788800000031",
            titolo="I Malavoglia",
            editore=ponte,
        )
    )
    sessione.add(
        Libro(isbn="9788800000062", titolo="Cuore", editore=ponte)
    )
    sessione.commit()

    cuore = sessione.get(Libro, "9788800000062")
    # dal libro all'editore
    print(cuore.editore_id, cuore.editore.nome)
    for libro in ponte.libri:  # dall'editore ai suoi libri
        print("-", libro.titolo)
