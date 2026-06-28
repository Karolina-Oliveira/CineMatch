"""Sortear controller - random media selection endpoint."""

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from database.connection import get_db
from services.midia_service import MidiaService
from schemas.midia import MidiaResponse

router = APIRouter(prefix="/sortear", tags=["Sorteio"])


@router.get("/", response_model=MidiaResponse)
def sortear_midia(
    tipo: Optional[str] = Query(None, description="Filtrar por tipo (FILME ou SERIE)"),
    genero: Optional[str] = Query(None, description="Filtrar por gênero"),
    db: Session = Depends(get_db),
):
    """Get a random media, optionally filtered by type and genre."""
    service = MidiaService(db)
    midia = service.sortear(tipo=tipo, genero=genero)
    if not midia:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Nenhuma mídia encontrada com os filtros informados.",
        )
    return midia