"""Avaliacao ORM model."""

from sqlalchemy import Column, Integer, Text, ForeignKey
from sqlalchemy.orm import relationship
from database.connection import Base


class Avaliacao(Base):
    """Represents a user's rating and comment for a media item."""

    __tablename__ = "avaliacao"

    id = Column(Integer, primary_key=True, index=True)
    nota = Column(Integer, nullable=False)  # 1 to 5
    comentario = Column(Text)
    usuario_id = Column(Integer, ForeignKey("usuario.id", ondelete="CASCADE"), nullable=False)
    midia_id = Column(Integer, ForeignKey("midia.id", ondelete="CASCADE"), nullable=False)

    usuario = relationship("Usuario", back_populates="avaliacoes")
    midia = relationship("Midia", back_populates="avaliacoes")