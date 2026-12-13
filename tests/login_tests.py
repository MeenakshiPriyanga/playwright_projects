# Test

import os
from pathlib import Path

from playwright.sync_api import sync_playwright

from pages.login_page import LoginPage


def test_login():
    headless = os.getenv("PLAYWRIGHT_HEADLESS", "true").lower() not in {"false", "0", "no"}
    screenshots_dir = Path(__file__).resolve().parent.parent / "reports" / "screenshots"
    screenshots_dir.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        page = browser.new_page()

        try:
            login = LoginPage(page)
            login.open()
            login.login("standard_user", "secret_sauce")
            page.screenshot(path=str(screenshots_dir / "login_success.png"), full_page=True)
        except Exception:
            page.screenshot(path=str(screenshots_dir / "login_failure.png"), full_page=True)
            raise
        finally:
            browser.close()



# inventory.add_backpack()

# cart = inventory.go_to_cart()

# cart.verify_product("Sauce Labs Backpack")

# checkout = cart.checkout()

# checkout.fill_information(
#     "John",
#     "Doe",
#     "600001"
# )

# checkout.finish()

# checkout.verify_success()

# Notice how the test reads like a business process, not a sequence of UI clicks.

