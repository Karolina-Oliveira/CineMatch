"""Ranking controller - media ranking endpoint."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.connection import get_db
from services.midia_service import MidiaService
from schemas.midia import MidiaResponse

router = APIRouter(prefix="/ranking", tags=["Ranking"])


@router.get("/")
def get_ranking(db: Session = Depends(get_db)):
    """Get media ranking by average rating."""
    service = MidiaService(db)
    results = service.get_ranking()
    ranking = []
    for midia, media, total in results:
        ranking.append(
            {
                "midia": MidiaResponse.model_validate(midia),
                "media_avaliacoes": round(float(media), 2) if media else 0.0,
                "total_avaliacoes": total,
            }
        )
    return ranking