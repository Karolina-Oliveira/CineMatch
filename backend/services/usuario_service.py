"""Usuario service - business logic."""

from sqlalchemy.orm import Session
from models.usuario import Usuario
from repositories.usuario_repository import UsuarioRepository
from schemas.usuario import UsuarioCreate


class UsuarioService:
    """Service layer for Usuario operations."""

    def __init__(self, db: Session):
        self.repository = UsuarioRepository(db)

    def create(self, data: UsuarioCreate) -> Usuario:
        if self.repository.get_by_email(data.email):
            raise ValueError("Email já cadastrado")
        usuario = Usuario(
            nome=data.nome,
            email=data.email,
            senha=data.senha,
        )
        return self.repository.create(usuario)

    def get_by_id(self, usuario_id: int) -> Usuario | None:
        return self.repository.get_by_id(usuario_id)

    def get_all(self) -> list[Usuario]:
        return self.repository.get_all()