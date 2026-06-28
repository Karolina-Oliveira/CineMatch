"""Avaliacao repository - data access operations."""

from sqlalchemy.orm import Session
from models.avaliacao import Avaliacao


class AvaliacaoRepository:
    """Repository for Avaliacao CRUD operations."""

    def __init__(self, db: Session):
        self.db = db

    def create(self, avaliacao: Avaliacao) -> Avaliacao:
        self.db.add(avaliacao)
        self.db.commit()
        self.db.refresh(avaliacao)
        return avaliacao

    def get_by_midia(self, midia_id: int) -> list[Avaliacao]:
        return (
            self.db.query(Avaliacao)
            .filter(Avaliacao.midia_id == midia_id)
            .order_by(Avaliacao.id.desc())
            .all()
        )

    def get_all(self) -> list[Avaliacao]:
        return self.db.query(Avaliacao).all()