def test_user_registration(client):
    response = client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "testuser@example.com",
            "password": "testpassword123"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "User registered successfully"
    assert response.json()["email"] == "testuser@example.com"

def test_duplicate_registration(client):

    user_data = {
        "name": "Test User",
        "email": "testuser@example.com",
        "password": "testpassword123"
    }

    # First registration
    client.post("/auth/register", json=user_data)

    # Second registration with the same email
    response = client.post("/auth/register", json=user_data)

    assert response.status_code == 400
    assert response.json()["detail"] == "Email already registered"

def test_user_login(client):

    # Register a user first
    client.post(
        "/auth/register",
        json={
            "name": "Login User",
            "email": "loginuser@example.com",
            "password": "password123"
        }
    )

    # Login using registered credentials
    response = client.post(
        "/auth/login",
        json={
            "email": "loginuser@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"

def test_login_wrong_password(client):

    # Register a user
    client.post(
        "/auth/register",
        json={
            "name": "Wrong Password User",
            "email": "wronguser@example.com",
            "password": "correct123"
        }
    )

    # Attempt login with incorrect password
    response = client.post(
        "/auth/login",
        json={
            "email": "wronguser@example.com",
            "password": "wrong12345"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"
