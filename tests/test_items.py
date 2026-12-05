def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_create_item(client):
    response = client.post("/items", json={"name": "Pen", "price": 10})

    assert response.status_code == 201
    body = response.get_json()
    assert body["id"] == 1
    assert body["name"] == "Pen"
    assert body["price"] == 10


def test_create_item_without_name_returns_400(client):
    response = client.post("/items", json={"price": 10})

    assert response.status_code == 400


def test_list_items_starts_empty(client):
    response = client.get("/items")

    assert response.status_code == 200
    assert response.get_json() == []


def test_get_item(client):
    client.post("/items", json={"name": "Pen"})

    response = client.get("/items/1")

    assert response.status_code == 200
    assert response.get_json()["name"] == "Pen"


def test_get_missing_item_returns_404(client):
    response = client.get("/items/999")

    assert response.status_code == 404


def test_update_item(client):
    client.post("/items", json={"name": "Pen", "price": 10})

    response = client.put("/items/1", json={"name": "Gel Pen", "price": 15})

    assert response.status_code == 200
    assert response.get_json() == {"id": 1, "name": "Gel Pen", "price": 15}


def test_update_missing_item_returns_404(client):
    response = client.put("/items/999", json={"name": "X"})

    assert response.status_code == 404


def test_delete_item(client):
    client.post("/items", json={"name": "Pen"})

    response = client.delete("/items/1")

    assert response.status_code == 204
    assert client.get("/items/1").status_code == 404


def test_delete_missing_item_returns_404(client):
    response = client.delete("/items/999")

    assert response.status_code == 404
