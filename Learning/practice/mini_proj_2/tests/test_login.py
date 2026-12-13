import pytest

from pages.login_page import LoginPage
import logging

@pytest.mark.smoke
@pytest.mark.parametrize("user_data", [
    {"username": "standard_user", "password": "secret_sauce", "expected_url": "https://www.saucedemo.com/inventory.html"},
    {"username": "locked_out_user", "password": "secret_sauce", "expected_url": "https://www.saucedemo.com/"},
    {"username": "problem_user", "password": "secret_sauce", "expected_url": "https://www.saucedemo.com/inventory.html"},
])
def test_login(page, user_data, base_url):
    logger = logging.getLogger(__name__)
    logger.info("Opening Login Page")
    login_page = LoginPage(page)
    login_page.open(base_url)
    login_page.login(user_data["username"], user_data["password"])
    login_page.expect_login_success(user_data["expected_url"])
    logger.info("Login completed")
