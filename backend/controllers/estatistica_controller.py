"""Estatistica controller - API endpoints for statistics."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.connection import get_db
from services.estatistica_service import EstatisticaService
from schemas.estatistica import EstatisticaResponse

router = APIRouter(prefix="/estatisticas", tags=["Estatísticas"])


@router.get("/", response_model=EstatisticaResponse)
def get_estatisticas(db: Session = Depends(get_db)):
    """Get system statistics."""
    service = EstatisticaService(db)
    return service.get_estatisticas()