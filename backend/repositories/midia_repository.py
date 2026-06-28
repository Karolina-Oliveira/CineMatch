"""Midia repository - data access operations."""

from typing import Optional
from sqlalchemy import func
from sqlalchemy.orm import Session
from models.midia import Midia
from models.avaliacao import Avaliacao


class MidiaRepository:
    """Repository for Midia CRUD and query operations."""

    def __init__(self, db: Session):
        self.db = db

    def create(self, midia: Midia) -> Midia:
        self.db.add(midia)
        self.db.commit()
        self.db.refresh(midia)
        return midia

    def get_by_id(self, midia_id: int) -> Midia | None:
        return self.db.query(Midia).filter(Midia.id == midia_id).first()

    def get_all(
        self,
        titulo: Optional[str] = None,
        genero: Optional[str] = None,
        tipo: Optional[str] = None,
    ) -> list[Midia]:
        query = self.db.query(Midia)
        if titulo:
            query = query.filter(Midia.titulo.ilike(f"%{titulo}%"))
        if genero:
            query = query.filter(Midia.genero.ilike(f"%{genero}%"))
        if tipo:
            query = query.filter(Midia.tipo == tipo.upper())
        return query.order_by(Midia.titulo).all()

    def update(self, midia: Midia) -> Midia:
        self.db.commit()
        self.db.refresh(midia)
        return midia

    def delete(self, midia: Midia) -> None:
        self.db.delete(midia)
        self.db.commit()

    def get_random(
        self,
        tipo: Optional[str] = None,
        genero: Optional[str] = None,
    ) -> Midia | None:
        query = self.db.query(Midia)
        if tipo:
            query = query.filter(Midia.tipo == tipo.upper())
        if genero:
            query = query.filter(Midia.genero.ilike(f"%{genero}%"))
        return query.order_by(func.random()).first()

    def get_ranking(self) -> list[tuple[Midia, float, int]]:
        """Return medias ordered by average rating (descending)."""
        results = (
            self.db.query(
                Midia,
                func.avg(Avaliacao.nota).label("media"),
                func.count(Avaliacao.id).label("total"),
            )
            .join(Avaliacao, Avaliacao.midia_id == Midia.id)
            .group_by(Midia.id)
            .order_by(func.avg(Avaliacao.nota).desc())
            .all()
        )
        return results