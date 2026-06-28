# Test configuration and fixtures.

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database.connection import Base, get_db
from main import app
import models  # noqa: F401 - ensure all models are loaded

SQLALCHEMY_DATABASE_URL = "sqlite://"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    "Create a fresh database for each test."""
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()

    # Seed initial data
    from models.usuario import Usuario
    from models.midia import Midia

    usuario = Usuario(nome="Test User", email="test@test.com", senha="123456")
    session.add(usuario)
    session.commit()

    midia = Midia(
        titulo="Interestelar",
        tipo="FILME",
        genero="Ficção Científica",
        ano=2014,
        sinopse="Test sinopse",
        capa_url=None,
    )
    session.add(midia)
    session.commit()

    midia2 = Midia(
        titulo="Breaking Bad",
        tipo="SERIE",
        genero="Drama",
        ano=2008,
        sinopse="Test sinopse 2",
        capa_url=None,
    )
    session.add(midia2)
    session.commit()

    yield session
    session.close()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    """Test client with overridden database dependency."""

    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()