"""ListaMidia association table (N:M relationship)."""

from sqlalchemy import Table, Column, Integer, ForeignKey
from database.connection import Base

lista_midia = Table(
    "lista_midia",
    Base.metadata,
    Column("lista_id", Integer, ForeignKey("lista.id", ondelete="CASCADE"), primary_key=True),
    Column("midia_id", Integer, ForeignKey("midia.id", ondelete="CASCADE"), primary_key=True),
)