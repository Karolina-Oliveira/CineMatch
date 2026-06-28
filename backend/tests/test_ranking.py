"""Tests for the ranking endpoint."""


def test_get_ranking(client):
    """Test getting the media ranking."""
    # Add some ratings
    client.post("/avaliacoes/", json={"nota": 5, "comentario": "Great", "usuario_id": 1, "midia_id": 1})
    client.post("/avaliacoes/", json={"nota": 3, "comentario": "Ok", "usuario_id": 1, "midia_id": 2})

    response = client.get("/ranking/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1

    # Verify ordering (descending by average)
    for i in range(len(data) - 1):
        assert data[i]["media_avaliacoes"] >= data[i + 1]["media_avaliacoes"]


def test_ranking_has_media_info(client):
    """Test that ranking entries contain media information."""
    client.post("/avaliacoes/", json={"nota": 4, "comentario": "Good", "usuario_id": 1, "midia_id": 1})

    response = client.get("/ranking/")
    assert response.status_code == 200
    data = response.json()
    assert "midia" in data[0]
    assert "media_avaliacoes" in data[0]
    assert "total_avaliacoes" in data[0]