def test_register_user_returns_201_and_hides_password(client):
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
    
    

def test_register_duplicate_email_returns_409(client):
    user = {
        "name": "Astha",
        "email": "astha@example.com",
        "password": "secret123",
    }
    client.post("/api/auth/register", json=user)

    response = client.post("/api/auth/register", json=user)

    assert response.status_code == 409
    assert "already" in response.json()["detail"].lower()