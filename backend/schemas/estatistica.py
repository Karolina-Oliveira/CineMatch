"""Pydantic schemas for Estatistica."""

from pydantic import BaseModel


class EstatisticaResponse(BaseModel):
    total_midias: int
    total_filmes: int
    total_series: int
    total_listas: int
    total_avaliacoes: int
    media_geral: float