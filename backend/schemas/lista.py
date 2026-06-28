"""Pydantic schemas for Lista."""

from pydantic import BaseModel, Field
from schemas.midia import MidiaResponse


class ListaCreate(BaseModel):
    nome: str = Field(..., min_length=1, max_length=255)
    usuario_id: int


class ListaResponse(BaseModel):
    id: int
    nome: str
    usuario_id: int

    class Config:
        from_attributes = True


class ListaDetalhesResponse(ListaResponse):
    midias: list[MidiaResponse] = []


class AddMidiaToLista(BaseModel):
    midia_id: int