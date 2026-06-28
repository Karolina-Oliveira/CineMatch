"""Lista repository - data access operations."""

from sqlalchemy.orm import Session
from models.lista import Lista
from models.midia import Midia
from models.lista_midia import lista_midia


class ListaRepository:
    """Repository for Lista and ListaMidia operations."""

    def __init__(self, db: Session):
        self.db = db

    def create(self, lista: Lista) -> Lista:
        self.db.add(lista)
        self.db.commit()
        self.db.refresh(lista)
        return lista

    def get_by_id(self, lista_id: int) -> Lista | None:
        return self.db.query(Lista).filter(Lista.id == lista_id).first()

    def get_all(self) -> list[Lista]:
        return self.db.query(Lista).order_by(Lista.nome).all()

    def add_midia(self, lista_id: int, midia_id: int) -> bool:
        lista = self.get_by_id(lista_id)
        midia = self.db.query(Midia).filter(Midia.id == midia_id).first()
        if not lista or not midia:
            return False
        if midia in lista.midias:
            return False
        lista.midias.append(midia)
        self.db.commit()
        return True

    def remove_midia(self, lista_id: int, midia_id: int) -> bool:
        lista = self.get_by_id(lista_id)
        midia = self.db.query(Midia).filter(Midia.id == midia_id).first()
        if not lista or not midia:
            return False
        if midia not in lista.midias:
            return False
        lista.midias.remove(midia)
        self.db.commit()
        return True

    def delete(self, lista: Lista) -> None:
        self.db.delete(lista)
        self.db.commit()