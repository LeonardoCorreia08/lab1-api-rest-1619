import pytest

from app import app


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_health_returns_student_id_1619(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    # Falha intencional para demonstrar a barreira da CI.
    assert data["student_id"] == "0000"


def test_update_device_without_nome_returns_400(client):
    response = client.put(
        "/api/v1/devices/device-1619",
        json={"status": "ativo"},
        headers={"X-Student-ID": "1619"},
    )
    assert response.status_code == 400
    assert response.get_json()["student_id"] == "1619"


def test_update_device_with_nome_returns_200(client):
    response = client.put(
        "/api/v1/devices/device-1619",
        json={"nome": "Sensor simulado 1619"},
        headers={"X-Student-ID": "1619"},
    )
    assert response.status_code == 200
    assert response.get_json()["student_id"] == "1619"
