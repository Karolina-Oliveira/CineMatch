"""Avaliacao controller - API endpoints for Avaliacao."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database.connection import get_db
from services.avaliacao_service import AvaliacaoService
from schemas.avaliacao import AvaliacaoCreate, AvaliacaoResponse

router = APIRouter(prefix="/avaliacoes", tags=["Avaliações"])


@router.post("/", response_model=AvaliacaoResponse, status_code=status.HTTP_201_CREATED)
def create_avaliacao(data: AvaliacaoCreate, db: Session = Depends(get_db)):
    """Create a new rating."""
    service = AvaliacaoService(db)
    try:
        avaliacao = service.create(data)
        return AvaliacaoResponse(
            id=avaliacao.id,
            nota=avaliacao.nota,
            comentario=avaliacao.comentario,
            usuario_id=avaliacao.usuario_id,
            midia_id=avaliacao.midia_id,
            usuario_nome=avaliacao.usuario.nome if avaliacao.usuario else None,
        )
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/midia/{midia_id}", response_model=list[AvaliacaoResponse])
def get_avaliacoes_by_midia(midia_id: int, db: Session = Depends(get_db)):
    """Get all ratings for a media."""
    service = AvaliacaoService(db)
    avaliacoes = service.get_by_midia(midia_id)
    return [
        AvaliacaoResponse(
            id=a.id,
            nota=a.nota,
            comentario=a.comentario,
            usuario_id=a.usuario_id,
            midia_id=a.midia_id,
            usuario_nome=a.usuario.nome if a.usuario else None,
        )
        for a in avaliacoes
    ]