from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_product_and_order_flow():
    prod = client.post("/products", json={
        "name": "Mechanical Keyboard",
        "category": "electronics",
        "price": 99.5,
        "stock": 5,
    })
    assert prod.status_code == 201
    product_id = prod.json()["id"]

    order = client.post("/orders", json={
        "customer_email": "buyer@example.com",
        "items": [{"product_id": product_id, "quantity": 2}],
    })
    assert order.status_code == 201
    assert order.json()["total_amount"] == 199.0

    # Exceeding remaining stock (3) should fail with 409
    bad_order = client.post("/orders", json={
        "customer_email": "buyer@example.com",
        "items": [{"product_id": product_id, "quantity": 4}],
    })
    assert bad_order.status_code == 409
