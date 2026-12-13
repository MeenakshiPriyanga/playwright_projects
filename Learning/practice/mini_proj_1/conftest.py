import sys
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[3]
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


@pytest.fixture
def student():
    return {"name": "Priya", "class_name": "2A"}


@pytest.fixture
def database():
    data = {"user": "Priya", "status": "active"}
    print("Creating db")
    yield data
    print("Disconnect DB")