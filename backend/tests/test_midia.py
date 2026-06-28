"""Tests for Midia CRUD operations."""


def test_create_midia(client):
    """Test creating a new media."""
    response = client.post(
        "/midias/",
        json={
            "titulo": "Inception",
            "tipo": "FILME",
            "genero": "Ação",
            "ano": 2010,
            "sinopse": "Um ladrão que rouba segredos.",
            "capa_url": None,
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["titulo"] == "Inception"
    assert data["tipo"] == "FILME"
    assert data["id"] is not None


def test_get_midias(client):
    """Test listing all medias."""
    response = client.get("/midias/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2


def test_get_midia_by_id(client):
    """Test getting a specific media."""
    response = client.get("/midias/1")
    assert response.status_code == 200
    data = response.json()
    assert data["titulo"] == "Interestelar"


def test_get_midia_not_found(client):
    """Test getting a non-existent media."""
    response = client.get("/midias/9999")
    assert response.status_code == 404


def test_update_midia(client):
    """Test updating a media."""
    response = client.put(
        "/midias/1",
        json={"titulo": "Interestelar - Atualizado", "ano": 2015},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["titulo"] == "Interestelar - Atualizado"
    assert data["ano"] == 2015


def test_delete_midia(client):
    """Test deleting a media."""
    # Create a media to delete
    create_resp = client.post(
        "/midias/",
        json={
            "titulo": "ToDelete",
            "tipo": "FILME",
            "genero": "Drama",
            "ano": 2020,
        },
    )
    midia_id = create_resp.json()["id"]

    # Delete it
    response = client.delete(f"/midias/{midia_id}")
    assert response.status_code == 204

    # Verify it's gone
    get_resp = client.get(f"/midias/{midia_id}")
    assert get_resp.status_code == 404


def test_filter_midia_by_tipo(client):
    """Test filtering medias by type."""
    response = client.get("/midias/?tipo=FILME")
    assert response.status_code == 200
    data = response.json()
    assert all(m["tipo"] == "FILME" for m in data)


def test_search_midia_by_titulo(client):
    """Test searching medias by title."""
    response = client.get("/midias/?titulo=Interestelar")
    assert response.status_code == 200
    data = response.json()
    assert any("Interestelar" in m["titulo"] for m in data)