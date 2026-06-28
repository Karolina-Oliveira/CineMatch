"""Tests for the sorteio (random selection) endpoint."""

def test_sortear_midia(client):
    """Test random media selection."""
    response = client.get("/sortear/")
    assert response.status_code == 200
    data = response.json()
    assert "titulo" in data
    assert "tipo" in data


def test_sortear_midia_by_tipo_filme(client):
    """Test random media selection filtered by type FILME."""
    response = client.get("/sortear/?tipo=FILME")
    assert response.status_code == 200
    data = response.json()
    assert data["tipo"] == "FILME"


def test_sortear_midia_by_tipo_serie(client):
    """Test random media selection filtered by type SERIE."""
    response = client.get("/sortear/?tipo=SERIE")
    assert response.status_code == 200
    data = response.json()
    assert data["tipo"] == "SERIE"


def test_sortear_midia_by_genero(client):
    """Test random media selection filtered by genre."""
    response = client.get("/sortear/?genero=Drama")
    assert response.status_code == 200
    data = response.json()
    assert "Drama" in data["genero"]


def test_sortear_midia_no_results(client):
    """Test random selection with no matching results."""
    response = client.get("/sortear/?tipo=FILME&genero=NonExistentGenre")
    assert response.status_code == 404