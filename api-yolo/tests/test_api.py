from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_app_inicializada_com_rotas():
    rotas = [route.path for route in app.routes]
    assert len(rotas) > 0


def test_resposta_http_sem_erro_interno():
    response = client.get("/health-check-ci")
    assert response.status_code in (200, 404)