# Phase 1 Practice Exercises
# Open https://example.com and print the title.
# Launch Chromium, Firefox, and WebKit using the same script.
# Run the script in both headless and headed modes.
# Set a custom viewport to 1920 × 1080.
# Take a full-page screenshot.
# Print the current URL and page title.
# Create two browser contexts and navigate each to different websites.
# Open two tabs within the same browser context.
# Experiment with slow_mo values (250 ms, 500 ms, 1000 ms) and observe the behavior.
# Modify the user agent and verify it on a browser information website.


from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # Launch Chromium, Firefox, and WebKit using the same script.
    for browser_type in [p.chromium, p.firefox, p.webkit]:
        browser = browser_type.launch(slow_mo=500,headless=False)
        print(f"Running in {browser_type.name} browser")
        context = browser.new_context(viewport={"width": 1920, "height": 1080})
        page = context.new_page()
        page.goto("https://example.com")
        page.screenshot(path=f"SS/screenshot_{browser_type.name}.png", full_page=True)
        print(f"Title: {page.title()}")
        print(f"Current URL: {page.url}")
        
        context1 = browser.new_context(user_agent="My Browser")
        page1 = context1.new_page()
        page1.goto("https://example.org")
        print(f"Context 1 - Title: {page1.title()}")
        context2 = browser.new_context(user_agent="My Browser 2")
        page2 = context2.new_page()
        page2.goto("https://example.net")
        print(f"Context 2 - Title: {page2.title()}")
        page3 = context2.new_page()
        page3.goto("https://amazon.com")
        print(f"Context 2 - Tab 2 Title: {page3.title()}")
        context.close()
        context1.close()
        context2.close()
        browser.close()
        