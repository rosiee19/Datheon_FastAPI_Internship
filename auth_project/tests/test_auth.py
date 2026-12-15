import pytest
from fastapi.testclient import TestClient

from app.database import fake_users_db, seed_admin
from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_db():
    fake_users_db.clear()
    seed_admin()
    yield


def register(username="roshini", password="StrongPass1"):
    return client.post("/auth/register", json={"username": username, "password": password})


def login(username="roshini", password="StrongPass1"):
    return client.post("/auth/login", data={"username": username, "password": password})


def auth_header(token):
    return {"Authorization": f"Bearer {token}"}


def test_register_success():
    r = register()
    assert r.status_code == 201
    assert r.json() == {"username": "roshini", "role": "user"}


def test_register_duplicate():
    register()
    assert register().status_code == 409


def test_register_weak_password_rejected():
    assert register(password="123").status_code == 422


def test_password_is_hashed():
    register()
    assert fake_users_db["roshini"]["hashed_password"] != "StrongPass1"


def test_login_success_returns_token():
    register()
    r = login()
    assert r.status_code == 200
    assert r.json()["token_type"] == "bearer"


def test_login_wrong_password():
    register()
    assert login(password="WrongPass99").status_code == 401


def test_protected_route_without_token():
    assert client.get("/users/me").status_code == 401


def test_protected_route_with_invalid_token():
    assert client.get("/users/me", headers=auth_header("fake.token.here")).status_code == 401


def test_protected_route_with_valid_token():
    register()
    token = login().json()["access_token"]
    r = client.get("/users/me", headers=auth_header(token))
    assert r.status_code == 200
    assert r.json()["username"] == "roshini"


def test_normal_user_forbidden_on_admin_route():
    register()
    token = login().json()["access_token"]
    assert client.get("/users/", headers=auth_header(token)).status_code == 403


def test_admin_can_list_users():
    token = login("admin", "Admin@12345").json()["access_token"]
    r = client.get("/users/", headers=auth_header(token))
    assert r.status_code == 200
    assert len(r.json()) >= 1


def test_admin_can_promote_user():
    register()
    admin_token = login("admin", "Admin@12345").json()["access_token"]
    r = client.put("/users/roshini/role", json={"role": "admin"}, headers=auth_header(admin_token))
    assert r.status_code == 200
    assert r.json()["role"] == "admin"