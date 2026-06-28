"""Midia ORM model."""

from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from database.connection import Base


class Midia(Base):
    """Represents a movie or series in the catalog."""

    __tablename__ = "midia"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(255), nullable=False)
    tipo = Column(String(10), nullable=False)  # FILME | SERIE
    genero = Column(String(100), nullable=False)
    ano = Column(Integer, nullable=False)
    sinopse = Column(Text)
    capa_url = Column(String(500))

    avaliacoes = relationship("Avaliacao", back_populates="midia", cascade="all, delete-orphan")
    listas = relationship("Lista", secondary="lista_midia", back_populates="midias")