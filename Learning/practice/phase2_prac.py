# Phase 2 Practice Exercises
# Open https://example.com and locate the heading using get_by_role().
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://example.com")
    heading_locator = page.get_by_role("heading", name="Example Domain")
    assert heading_locator.is_visible()
    context.close()
    browser.close()
# Visit a login page (or a demo site) and locate:
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://https://practicetestautomation.com/practice-test-login/")  # Replace with an actual login page URL
# Username using get_by_label()
    page.get_by_label("Username").fill("student")  # Replace with actual username
# Password using get_by_placeholder()
    page.get_by_placeholder("Password").fill("Password123")  # Replace with actual password
# Login button using get_by_role()
    page.get_by_role("button", name="Submit").click()
# Create the same locator using CSS, XPath, and get_by_role(), then compare readability.
# Trigger a Strict Mode error by using a locator that matches multiple elements, then fix it with first() or a more specific locator.
# Build a locator chain that finds an element inside a specific container.
# Use filter(has_text=...) to select a row from a table.
    
# Count all links on a page with locator.count().
# Print the text of every heading (<h1>, <h2>, etc.) on a page.
# Write assertions using expect() for:
# Page title
# URL
# Visible heading
# Use playwright codegen on a sample website and compare the generated locators with what you would write manually.