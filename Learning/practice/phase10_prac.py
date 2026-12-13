import pytest
from playwright.sync_api import Playwright


@pytest.mark.parametrize("url,status", [("https://example.com", 200)])
def test_get_user(playwright: Playwright, url: str, status: int):
    api = playwright.request.new_context(base_url=url)

    try:
        response = api.get("/")
        assert response.status == status
    finally:
        api.dispose()