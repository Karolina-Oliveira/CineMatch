"""Lista ORM model."""

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database.connection import Base


class Lista(Base):
    """Represents a user's custom list of media items."""

    __tablename__ = "lista"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(255), nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuario.id", ondelete="CASCADE"), nullable=False)

    usuario = relationship("Usuario", back_populates="listas")
    midias = relationship("Midia", secondary="lista_midia", back_populates="listas")