from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# ------------------ TEST PRODUCTS ------------------

def test_get_products():
    response = client.get("/products")
    assert response.status_code == 200


def test_add_product():
    response = client.post("/products", json={
        "name": "Test Product",
        "description": "Testing",
        "price": 100,
        "stock": 10,
        "category_id": 1
    })
    assert response.status_code == 200


# ------------------ TEST CART ------------------

def test_add_to_cart():
    response = client.post("/cart/add", json={
        "user_id": 1,
        "product_id": 1,
        "quantity": 1
    })
    assert response.status_code == 200


# ------------------ TEST ORDER ------------------

def test_place_order():
    response = client.post("/orders?user_id=1")
    assert response.status_code == 200


def test_order_history():
    response = client.get("/orders/1")
    assert response.status_code == 200


# ------------------ TEST VALIDATION ------------------

def test_invalid_user():
    response = client.post("/orders?user_id=-1")
    assert response.status_code == 400


def test_empty_cart():
    response = client.post("/orders?user_id=999")
    assert response.status_code in [400, 404]