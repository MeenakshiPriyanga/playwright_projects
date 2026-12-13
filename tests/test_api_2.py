import pytest
import requests


@pytest.fixture(scope="session")
def auth_headers():
    login_url = "https://httpbin.org/post"
    payload = {
        "username": "admin",
        "password": "secret_password",
        "access_token": "demo-token",
    }

    response = requests.post(login_url, json=payload, timeout=10)
    response.raise_for_status()

    token = response.json()["json"]["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_get_user_profile(auth_headers):
    protected_url = "https://httpbin.org/anything"

    response = requests.get(protected_url, headers=auth_headers, timeout=10)
    response.raise_for_status()

    assert response.status_code == 200
    assert response.json()["headers"]["Authorization"] == auth_headers["Authorization"]
