from fastapi.testclient import TestClient
from main import app  # Se usar Flask, avise que ajustamos para app.test_client()

client = TestClient(app)


def test_app_exists():
    assert app is not None


def test_docs_ou_rota_principal():
    # Testa a documentação automática do FastAPI (sempre existe e garante cobertura inicial)
    response = client.get("/docs")
    assert response.status_code == 200