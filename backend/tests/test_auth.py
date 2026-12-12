from fastapi.testclient import TestClient
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.main import app  # pyright: ignore[reportMissingImports]

client = TestClient(app)


def test_register_user_returns_201_and_hides_password():
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Astha",
            "email": "astha@example.com",
            "password": "secret123",
        },
    )

    assert response.status_code == 201
    assert response.json()["email"] == "astha@example.com"
    assert "password" not in response.json()