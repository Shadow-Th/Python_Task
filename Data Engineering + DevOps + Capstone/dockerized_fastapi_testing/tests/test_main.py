from fastapi.testclient import TestClient
from app.main import app, get_db
import pytest

client = TestClient(app)

def test_create_and_read_product():
    new_prod = {"name": "Laptop", "sku": "LAP-101", "price": 999.99, "stock": 5}
    post_res = client.post("/products", json=new_prod)
    assert post_res.status_code == 201
    
    get_res = client.get("/products")
    assert any(item['sku'] == "LAP-101" for item in get_res.json())

def test_invalid_sku():
    bad_prod = {"name": "Phone", "sku": "invalid-sku", "price": 500, "stock": 10}
    response = client.post("/products", json=bad_prod)
    assert response.status_code == 422 