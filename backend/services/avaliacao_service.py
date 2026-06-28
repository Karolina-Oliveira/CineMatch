"""Avaliacao service - business logic."""

from sqlalchemy.orm import Session
from models.avaliacao import Avaliacao
from repositories.avaliacao_repository import AvaliacaoRepository
from repositories.usuario_repository import UsuarioRepository
from repositories.midia_repository import MidiaRepository
from schemas.avaliacao import AvaliacaoCreate


class AvaliacaoService:
    """Service layer for Avaliacao operations."""

    def __init__(self, db: Session):
        self.repository = AvaliacaoRepository(db)
        self.usuario_repo = UsuarioRepository(db)
        self.midia_repo = MidiaRepository(db)

    def create(self, data: AvaliacaoCreate) -> Avaliacao:
        if not self.usuario_repo.get_by_id(data.usuario_id):
            raise ValueError("Usuário não encontrado")
        if not self.midia_repo.get_by_id(data.midia_id):
            raise ValueError("Mídia não encontrada")
        avaliacao = Avaliacao(
            nota=data.nota,
            comentario=data.comentario,
            usuario_id=data.usuario_id,
            midia_id=data.midia_id,
        )
        return self.repository.create(avaliacao)

    def get_by_midia(self, midia_id: int) -> list[Avaliacao]:
        return self.repository.get_by_midia(midia_id)