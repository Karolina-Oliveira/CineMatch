"""Midia controller - API endpoints for Midia."""

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from database.connection import get_db
from services.midia_service import MidiaService
from schemas.midia import MidiaCreate, MidiaUpdate, MidiaResponse

router = APIRouter(prefix="/midias", tags=["Mídias"])


@router.get("/", response_model=list[MidiaResponse])
def get_midias(
    titulo: Optional[str] = Query(None, description="Buscar por título"),
    genero: Optional[str] = Query(None, description="Filtrar por gênero"),
    tipo: Optional[str] = Query(None, description="Filtrar por tipo (FILME ou SERIE)"),
    db: Session = Depends(get_db),
):
    """List all medias with optional filters."""
    service = MidiaService(db)
    return service.get_all(titulo=titulo, genero=genero, tipo=tipo)


@router.get("/{midia_id}", response_model=MidiaResponse)
def get_midia(midia_id: int, db: Session = Depends(get_db)):
    """Get a media by ID."""
    service = MidiaService(db)
    midia = service.get_by_id(midia_id)
    if not midia:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Mídia não encontrada")
    return midia


@router.post("/", response_model=MidiaResponse, status_code=status.HTTP_201_CREATED)
def create_midia(data: MidiaCreate, db: Session = Depends(get_db)):
    """Create a new media."""
    service = MidiaService(db)
    return service.create(data)


@router.put("/{midia_id}", response_model=MidiaResponse)
def update_midia(midia_id: int, data: MidiaUpdate, db: Session = Depends(get_db)):
    """Update a media."""
    service = MidiaService(db)
    midia = service.update(midia_id, data)
    if not midia:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Mídia não encontrada")
    return midia


@router.delete("/{midia_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_midia(midia_id: int, db: Session = Depends(get_db)):
    """Delete a media."""
    service = MidiaService(db)
    if not service.delete(midia_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Mídia não encontrada")
    return None