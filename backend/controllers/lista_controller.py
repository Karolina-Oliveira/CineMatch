"""Lista controller - API endpoints for Lista."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database.connection import get_db
from services.lista_service import ListaService
from schemas.lista import ListaCreate, ListaResponse, ListaDetalhesResponse, AddMidiaToLista
from schemas.midia import MidiaResponse

router = APIRouter(prefix="/listas", tags=["Listas"])


@router.get("/", response_model=list[ListaResponse])
def get_listas(db: Session = Depends(get_db)):
    """List all lists."""
    service = ListaService(db)
    return service.get_all()


@router.post("/", response_model=ListaResponse, status_code=status.HTTP_201_CREATED)
def create_lista(data: ListaCreate, db: Session = Depends(get_db)):
    """Create a new list."""
    service = ListaService(db)
    try:
        return service.create(data)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/{lista_id}", response_model=ListaDetalhesResponse)
def get_lista(lista_id: int, db: Session = Depends(get_db)):
    """Get a list with its media items."""
    service = ListaService(db)
    lista = service.get_by_id(lista_id)
    if not lista:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lista não encontrada")
    return ListaDetalhesResponse(
        id=lista.id,
        nome=lista.nome,
        usuario_id=lista.usuario_id,
        midias=[MidiaResponse.model_validate(m) for m in lista.midias],
    )


@router.post("/{lista_id}/midias", status_code=status.HTTP_201_CREATED)
def add_midia_to_lista(
    lista_id: int,
    data: AddMidiaToLista,
    db: Session = Depends(get_db),
):
    """Add a media to a list."""
    service = ListaService(db)
    if not service.add_midia(lista_id, data.midia_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Não foi possível adicionar. Verifique se a lista, a mídia existem ou se já não está adicionada.",
        )
    return {"message": "Mídia adicionada à lista com sucesso"}


@router.delete("/{lista_id}/midias/{midia_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_midia_from_lista(lista_id: int, midia_id: int, db: Session = Depends(get_db)):
    """Remove a media from a list."""
    service = ListaService(db)
    if not service.remove_midia(lista_id, midia_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Não foi possível remover. Verifique se a lista e a mídia existem.",
        )
    return None


@router.delete("/{lista_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_lista(lista_id: int, db: Session = Depends(get_db)):
    """Delete a list."""
    service = ListaService(db)
    if not service.delete(lista_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lista não encontrada")
    return None