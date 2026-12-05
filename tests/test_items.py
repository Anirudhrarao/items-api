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
