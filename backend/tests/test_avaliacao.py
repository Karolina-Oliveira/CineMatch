"""Tests for Avaliacao operations."""

def test_create_avaliacao(client):
    """Test creating a rating."""
    response = client.post(
        "/avaliacoes/",
        json={
            "nota": 5,
            "comentario": "Excelente!",
            "usuario_id": 1,
            "midia_id": 1,
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["nota"] == 5
    assert data["comentario"] == "Excelente!"


def test_create_avaliacao_invalid_nota(client):
    """Test creating a rating with invalid note."""
    response = client.post(
        "/avaliacoes/",
        json={
            "nota": 10,
            "comentario": "Too high",
            "usuario_id": 1,
            "midia_id": 1,
        },
    )
    assert response.status_code == 422


def test_create_avaliacao_invalid_usuario(client):
    """Test creating a rating with non-existent user."""
    response = client.post(
        "/avaliacoes/",
        json={
            "nota": 4,
            "comentario": "Test",
            "usuario_id": 9999,
            "midia_id": 1,
        },
    )
    assert response.status_code == 400


def test_get_avaliacoes_by_midia(client):
    """Test getting ratings for a media."""
    # Create a rating first
    client.post(
        "/avaliacoes/",
        json={"nota": 4, "comentario": "Good", "usuario_id": 1, "midia_id": 1},
    )

    response = client.get("/avaliacoes/midia/1")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1