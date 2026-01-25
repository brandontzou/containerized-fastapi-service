from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_hello_endpoint_with_name():
    response = client.get("/hello?name=Brandon")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello Brandon"}


def test_hello_endpoint_missing_name():
    response = client.get("/hello")
    assert response.status_code == 422  # validation error from FastAPI


def test_root_endpoint_not_found():
    response = client.get("/")
    assert response.status_code == 404


def test_docs_endpoint():
    response = client.get("/docs")
    assert response.status_code == 200


def test_openapi_endpoint():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert "openapi" in response.json()