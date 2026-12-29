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
    assert data["student_id"] == "1619"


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


def test_root_page_lists_public_endpoints(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.mimetype == "text/html"
    assert "IoT Lab 4" in response.get_data(as_text=True)
    assert "/api/v1/summary" in response.get_data(as_text=True)

