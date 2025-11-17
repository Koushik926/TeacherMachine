import os
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_and_read_user():
    # Use a deterministic username to make test repeatable
    payload = {"username": "testuser", "email": "test@example.com"}
    r = client.post("/api/users/", json=payload)
    assert r.status_code == 200, r.text
    data = r.json()
    assert data["username"] == payload["username"]
    uid = data["id"]

    r2 = client.get(f"/api/users/{uid}")
    assert r2.status_code == 200
    assert r2.json()["email"] == payload["email"]
