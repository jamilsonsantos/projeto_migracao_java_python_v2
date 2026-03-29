from fastapi.testclient import TestClient

from src.app.main import app

client = TestClient(app)


def test_healthcheck():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_cadastrar_cliente():
    response = client.post(
        "/clientes",
        json={"nome": "Ana", "email": "ana@email.com", "limite_credito": 1000},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["nome"] == "Ana"
