from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_add_expense():
    response = client.post(
        "/expenses",
        json={
            "id": 101,
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31"
        }
    )

    assert response.status_code in [201, 400]


def test_get_expenses():
    response = client.get("/expenses")
    assert response.status_code == 200


def test_category():
    response = client.get("/expenses/category/Food")
    assert response.status_code == 200


def test_total():
    response = client.get("/expenses/total")
    assert response.status_code == 200


def test_delete():
    response = client.delete("/expenses/101")
    assert response.status_code == 201