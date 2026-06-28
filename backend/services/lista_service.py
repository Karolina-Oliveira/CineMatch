"""Lista service - business logic."""

from sqlalchemy.orm import Session
from models.lista import Lista
from repositories.lista_repository import ListaRepository
from repositories.usuario_repository import UsuarioRepository
from schemas.lista import ListaCreate


class ListaService:
    """Service layer for Lista operations."""

    def __init__(self, db: Session):
        self.repository = ListaRepository(db)
        self.usuario_repo = UsuarioRepository(db)

    def create(self, data: ListaCreate) -> Lista:
        if not self.usuario_repo.get_by_id(data.usuario_id):
            raise ValueError("Usuário não encontrado")
        lista = Lista(nome=data.nome, usuario_id=data.usuario_id)
        return self.repository.create(lista)

    def get_by_id(self, lista_id: int) -> Lista | None:
        return self.repository.get_by_id(lista_id)

    def get_all(self) -> list[Lista]:
        return self.repository.get_all()

    def add_midia(self, lista_id: int, midia_id: int) -> bool:
        return self.repository.add_midia(lista_id, midia_id)

    def remove_midia(self, lista_id: int, midia_id: int) -> bool:
        return self.repository.remove_midia(lista_id, midia_id)

    def delete(self, lista_id: int) -> bool:
        lista = self.repository.get_by_id(lista_id)
        if not lista:
            return False
        self.repository.delete(lista)
        return True