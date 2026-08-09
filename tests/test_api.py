import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_hello_default():
    response = client.get("/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}


def test_hello_with_name():
    response = client.get("/hello", params={"name": "Claude"})
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Claude!"}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


if __name__ == "__main__":
    test_hello_default()
    test_hello_with_name()
    test_health()
    print("test_api: PASSED")
