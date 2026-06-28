"""Tests for Lista operations."""

def test_create_lista(client):
    """Test creating a list."""
    response = client.post(
        "/listas/",
        json={"nome": "Minha Lista", "usuario_id": 1},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["nome"] == "Minha Lista"
    assert data["id"] is not None


def test_get_listas(client):
    """Test listing all lists."""
    client.post("/listas/", json={"nome": "Lista 1", "usuario_id": 1})
    response = client.get("/listas/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1


def test_get_lista_by_id(client):
    """Test getting a specific list."""
    create_resp = client.post("/listas/", json={"nome": "Test Lista", "usuario_id": 1})
    lista_id = create_resp.json()["id"]

    response = client.get(f"/listas/{lista_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["nome"] == "Test Lista"
    assert data["midias"] == []


def test_add_midia_to_lista(client):
    """Test adding a media to a list."""
    create_resp = client.post("/listas/", json={"nome": "Test Lista", "usuario_id": 1})
    lista_id = create_resp.json()["id"]

    response = client.post(
        f"/listas/{lista_id}/midias",
        json={"midia_id": 1},
    )
    assert response.status_code == 201

    # Verify it was added
    get_resp = client.get(f"/listas/{lista_id}")
    assert len(get_resp.json()["midias"]) == 1


def test_add_duplicate_midia_to_lista(client):
    """Test adding a duplicate media to a list."""
    create_resp = client.post("/listas/", json={"nome": "Test Lista", "usuario_id": 1})
    lista_id = create_resp.json()["id"]

    client.post(f"/listas/{lista_id}/midias", json={"midia_id": 1})
    response = client.post(f"/listas/{lista_id}/midias", json={"midia_id": 1})
    assert response.status_code == 400


def test_remove_midia_from_lista(client):
    """Test removing a media from a list."""
    create_resp = client.post("/listas/", json={"nome": "Test Lista", "usuario_id": 1})
    lista_id = create_resp.json()["id"]

    client.post(f"/listas/{lista_id}/midias", json={"midia_id": 1})

    response = client.delete(f"/listas/{lista_id}/midias/1")
    assert response.status_code == 204

    # Verify it was removed
    get_resp = client.get(f"/listas/{lista_id}")
    assert len(get_resp.json()["midias"]) == 0


def test_delete_lista(client):
    """Test deleting a list."""
    create_resp = client.post("/listas/", json={"nome": "To Delete", "usuario_id": 1})
    lista_id = create_resp.json()["id"]

    response = client.delete(f"/listas/{lista_id}")
    assert response.status_code == 204

    get_resp = client.get(f"/listas/{lista_id}")
    assert get_resp.status_code == 404