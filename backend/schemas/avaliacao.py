"""Pydantic schemas for Avaliacao."""

from typing import Optional
from pydantic import BaseModel, Field


class AvaliacaoCreate(BaseModel):
    nota: int = Field(..., ge=1, le=5)
    comentario: Optional[str] = None
    usuario_id: int
    midia_id: int


class AvaliacaoResponse(BaseModel):
    id: int
    nota: int
    comentario: Optional[str]
    usuario_id: int
    midia_id: int
    usuario_nome: Optional[str] = None

    class Config:
        from_attributes = True