from app.security import create_access_token, hash_password, verify_password


def test_password_hashing_and_jwt_unit():
    hashed = hash_password("SecretPass123")
    assert hashed != "SecretPass123"
    assert verify_password("SecretPass123", hashed) is True
    assert verify_password("WrongPass", hashed) is False

    token = create_access_token({"sub": "user-uuid-123"})
    assert isinstance(token, str) and len(token) > 20


def test_register_and_both_login_formats_integration(client):
    reg_res = client.post(
        "/users/register",
        json={"username": "  alice_m13  ", "email": "alice13@example.com", "password": "Password123"},
    )
    assert reg_res.status_code == 201
    body = reg_res.json()
    assert body["username"] == "alice_m13"
    assert "password_hash" not in body

    dup_res = client.post(
        "/users/register",
        json={"username": "alice_m13", "email": "alice13@example.com", "password": "Password123"},
    )
    assert dup_res.status_code == 400

    json_login = client.post(
        "/users/login",
        json={"username": "alice_m13", "password": "Password123"},
    )
    assert json_login.status_code == 200
    token = json_login.json()["access_token"]

    form_login = client.post(
        "/users/token",
        data={"username": "alice13@example.com", "password": "Password123"},
    )
    assert form_login.status_code == 200
    assert "access_token" in form_login.json()

    me_res = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert me_res.status_code == 200
    assert me_res.json()["email"] == "alice13@example.com"


def test_negative_auth_scenarios(client):
    unauth = client.get("/users/me")
    assert unauth.status_code == 401

    bad_token = client.get("/users/me", headers={"Authorization": "Bearer invalid.jwt.token"})
    assert bad_token.status_code == 401

    bad_login = client.post("/users/login", json={"username": "nobody", "password": "WrongPassword"})
    assert bad_login.status_code == 401
