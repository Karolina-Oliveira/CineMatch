"""Usuario ORM model."""

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database.connection import Base


class Usuario(Base):
    """Represents a user of the CineMatch system."""

    __tablename__ = "usuario"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    senha = Column(String(255), nullable=False)

    avaliacoes = relationship("Avaliacao", back_populates="usuario", cascade="all, delete-orphan")
    listas = relationship("Lista", back_populates="usuario", cascade="all, delete-orphan")