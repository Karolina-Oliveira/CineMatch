"""Estatistica service - business logic."""

from sqlalchemy.orm import Session
from sqlalchemy import func
from models.midia import Midia
from models.avaliacao import Avaliacao
from models.lista import Lista
from schemas.estatistica import EstatisticaResponse


class EstatisticaService:
    """Service layer for statistics."""

    def __init__(self, db: Session):
        self.db = db

    def get_estatisticas(self) -> EstatisticaResponse:
        total_midias = self.db.query(func.count(Midia.id)).scalar() or 0
        total_filmes = (
            self.db.query(func.count(Midia.id))
            .filter(Midia.tipo == "FILME")
            .scalar()
            or 0
        )
        total_series = (
            self.db.query(func.count(Midia.id))
            .filter(Midia.tipo == "SERIE")
            .scalar()
            or 0
        )
        total_listas = self.db.query(func.count(Lista.id)).scalar() or 0
        total_avaliacoes = self.db.query(func.count(Avaliacao.id)).scalar() or 0
        media_geral = self.db.query(func.avg(Avaliacao.nota)).scalar() or 0.0

        return EstatisticaResponse(
            total_midias=total_midias,
            total_filmes=total_filmes,
            total_series=total_series,
            total_listas=total_listas,
            total_avaliacoes=total_avaliacoes,
            media_geral=round(float(media_geral), 2),
        )