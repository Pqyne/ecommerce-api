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


def test_order_rollback_preserves_first_item_stock():
    p1 = client.post("/products", json={
        "name": "Mouse",
        "category": "electronics",
        "price": 40.0,
        "stock": 5,
    }).json()
    p2 = client.post("/products", json={
        "name": "Monitor",
        "category": "electronics",
        "price": 300.0,
        "stock": 1,
    }).json()

    res = client.post("/orders", json={
        "customer_email": "buyer@example.com",
        "items": [
            {"product_id": p1["id"], "quantity": 2},
            {"product_id": p2["id"], "quantity": 5},
        ],
    })
    assert res.status_code == 409

    products = {p["id"]: p for p in client.get("/products").json()}
    assert products[p1["id"]]["stock"] == 5
    assert products[p2["id"]]["stock"] == 1
