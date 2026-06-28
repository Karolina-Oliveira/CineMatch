"""Pydantic schemas for Midia."""

from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class TipoMidia(str, Enum):
    FILME = "FILME"
    SERIE = "SERIE"


class MidiaBase(BaseModel):
    titulo: str = Field(..., min_length=1, max_length=255)
    tipo: TipoMidia
    genero: str = Field(..., min_length=1, max_length=100)
    ano: int = Field(..., ge=1900, le=2100)
    sinopse: Optional[str] = None
    capa_url: Optional[str] = None


class MidiaCreate(MidiaBase):
    pass


class MidiaUpdate(BaseModel):
    titulo: Optional[str] = Field(None, min_length=1, max_length=255)
    tipo: Optional[TipoMidia] = None
    genero: Optional[str] = Field(None, min_length=1, max_length=100)
    ano: Optional[int] = Field(None, ge=1900, le=2100)
    sinopse: Optional[str] = None
    capa_url: Optional[str] = None


class MidiaResponse(MidiaBase):
    id: int

    class Config:
        from_attributes = True


class MidiaDetalhesResponse(MidiaResponse):
    avaliacoes: list = []
    media_avaliacoes: Optional[float] = None