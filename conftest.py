import sys
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright, Playwright

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from pages.login_page import LoginPage


@pytest.fixture
def login_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        yield LoginPage(page)
        browser.close()

##API
@pytest.fixture(scope="session")
def api_context(playwright: Playwright):
    api = playwright.request.new_context(base_url="https://jsonplaceholder.typicode.com")
    yield api
    api.dispose()
    # api = playwright.request.new_context(
    # base_url="https://api.example.com",
    # extra_http_headers={"Authorization": f"Bearer {token}"})
    
@pytest.fixture(scope="session")
def auth_token(api_context):
    response = api_context.post(
        "/login",
        data={
            "username": "test_user",
            "password": "secret"
        }
    )
    assert response.status == 200
    return response.json()["token"]    

@pytest.fixture(scope="session")
def authenticated_api(
    playwright,
    auth_token
):
    api = playwright.request.new_context(
        base_url="https://api.example.com",
        extra_http_headers={
            "Authorization":
                f"Bearer {auth_token}"
        }
    )
    yield api
    api.dispose()
    
# api_context
#      ↓
# Public API

# authenticated_api
#      ↓
# Protected API    