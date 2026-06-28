"""Midia service - business logic."""

from typing import Optional
from sqlalchemy.orm import Session
from models.midia import Midia
from repositories.midia_repository import MidiaRepository
from schemas.midia import MidiaCreate, MidiaUpdate


class MidiaService:
    """Service layer for Midia operations."""

    def __init__(self, db: Session):
        self.repository = MidiaRepository(db)

    def create(self, data: MidiaCreate) -> Midia:
        midia = Midia(
            titulo=data.titulo,
            tipo=data.tipo.value,
            genero=data.genero,
            ano=data.ano,
            sinopse=data.sinopse,
            capa_url=data.capa_url,
        )
        return self.repository.create(midia)

    def get_by_id(self, midia_id: int) -> Midia | None:
        return self.repository.get_by_id(midia_id)

    def get_all(
        self,
        titulo: Optional[str] = None,
        genero: Optional[str] = None,
        tipo: Optional[str] = None,
    ) -> list[Midia]:
        return self.repository.get_all(titulo=titulo, genero=genero, tipo=tipo)

    def update(self, midia_id: int, data: MidiaUpdate) -> Midia | None:
        midia = self.repository.get_by_id(midia_id)
        if not midia:
            return None
        update_data = data.model_dump(exclude_unset=True)
        if "tipo" in update_data and update_data["tipo"]:
            update_data["tipo"] = update_data["tipo"].value
        for field, value in update_data.items():
            setattr(midia, field, value)
        return self.repository.update(midia)

    def delete(self, midia_id: int) -> bool:
        midia = self.repository.get_by_id(midia_id)
        if not midia:
            return False
        self.repository.delete(midia)
        return True

    def sortear(
        self,
        tipo: Optional[str] = None,
        genero: Optional[str] = None,
    ) -> Midia | None:
        return self.repository.get_random(tipo=tipo, genero=genero)

    def get_ranking(self) -> list[tuple[Midia, float, int]]:
        return self.repository.get_ranking()