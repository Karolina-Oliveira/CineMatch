"""Pydantic schemas for Usuario."""

from pydantic import BaseModel, EmailStr, Field


class UsuarioBase(BaseModel):
    nome: str = Field(..., min_length=2, max_length=255)
    email: EmailStr


class UsuarioCreate(UsuarioBase):
    senha: str = Field(..., min_length=6, max_length=255)


class UsuarioResponse(UsuarioBase):
    id: int

    class Config:
        from_attributes = True