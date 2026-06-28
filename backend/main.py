"""
CineMatch API - Main application entry point.

This module configures the FastAPI application, includes all routers,
and handles startup events.
"""

from contextlib import asynccontextmanager
import time

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.connection import Base, engine, wait_for_database
from controllers.usuario_controller import router as usuario_router
from controllers.midia_controller import router as midia_router
from controllers.avaliacao_controller import router as avaliacao_router
from controllers.lista_controller import router as lista_router
from controllers.estatistica_controller import router as estatistica_router
from controllers.sortear_controller import router as sortear_router
from controllers.ranking_controller import router as ranking_router

# Import all models so Base.metadata is aware of them
import models  # noqa: F401


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan: wait for database and create tables."""
    print("Starting CineMatch API...")
    if wait_for_database():
        print("Database connection established.")
    else:
        print("WARNING: Could not connect to the database.")
    Base.metadata.create_all(bind=engine)
    print("Tables verified/created.")
    yield
    print("Shutting down CineMatch API...")


app = FastAPI(
    title="CineMatch API",
    description="Sistema de catálogo de filmes e séries - Sistemas Distribuídos",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(usuario_router)
app.include_router(midia_router)
app.include_router(avaliacao_router)
app.include_router(lista_router)
app.include_router(estatistica_router)
app.include_router(sortear_router)
app.include_router(ranking_router)


@app.get("/", tags=["Health"])
def health_check():
    """Health check endpoint."""
    return {
        "status": "online",
        "project": "CineMatch",
        "version": "1.0.0",
        "docs": "/docs",
    }