# Phase 4 Practice
# Exercise 1
# Open
# Google

# ↓

# Amazon

# ↓

# Back

# ↓

# Forward

# ↓

# Reload

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page1 = context.new_page()
    page1.goto("https://www.google.com/")
    page1.goto("https://www.amazon.com/")
    print(page1.url)
    page1.go_back()
    print(page1.url)
    page1.go_forward()
    print(page1.url)
    page1.reload()
    print(page1.url)
    page1.close()
    context.close()
    browser.close()

# Exercise 2
# Create
# Three tabs
# Print
# Title
# URL
# for each.
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page2 = context.new_page()
    page2.goto("https://www.flipkart.com/")
    print(page2.title())
    print(page2.url)
    page3 = context.new_page()
    page3.goto("https://www.amazon.com/")
    print(page3.title())
    print(page2.url)
    page4 = context.new_page()
    page4.goto("https://www.google.com/")
    print(page4.title())
    print(page2.url)
    context.close()
    browser.close()
    
# Exercise 3
# Create
# Two browser contexts
# Open different websites
# Print
# Cookies count
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context1 = browser.new_context()
    context2 = browser.new_context()
    cookies1 = context1.cookies()
    cookies2 = context2.cookies()
    page1 = context1.new_page()
    page2 = context1.new_page()
    
    page1.goto("https://www.amazon.com/")
    page2.goto("https://www.flipkart.com/")
    print(page1.url)
    print(page2.url)
    page3 = context2.new_page()
    page4 = context2.new_page()
    page3.goto("https://www.flipkart.com/")
    page4.goto("https://www.google.com/")
    print(page3.url)
    print(page4.url)
    cookies_count = len(cookies)
    print(f"Total cookies: {cookies_count}")
    context1.close()
    context2.close()
    browser.close()
   
# Exercise 4
# Go to https://the-internet.herokuapp.com/iframe
# Type inside the editor
# Verify the text
# This is great practice for frame_locator().

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/iframe")
    frame = page.frame_locator("#mce_0_ifr")
    frame.get_by_label("Your content goes here.").fill("1234")
    context.close()
    browser.close()


# Exercise 5
# Go to https://the-internet.herokuapp.com/javascript_alerts
# Handle:
# Alert
# Confirm
# Prompt
# Verify the result message after each interaction.

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.on("dialog",lambda dialog: dialog.accept())
    page.get_by_role("button", name="Click for JS Alert").click()
    
    page.on("dialog",lambda dialog: dialog.accept())
    page.get_by_role("button", name="Click for JS Alert").click()
    
    page.on("dialog", lambda dialog: dialog.accept("My answer"))
    page.get_by_role("button", name="Click for JS Confirm").click()
    
    expect(page.locator("#result")).to_contain_text("You entered:")

    context.close()
    browser.close()

# OR

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # --- 1. First Alert ---
    # Register an inline, short-lived handler
    handler_alert = lambda d: d.accept()
    page.on("dialog", handler_alert)
    page.get_by_role("button", name="Click for JS Alert").click()
    page.remove_listener("dialog", handler_alert)  # Clean it up immediately

    # --- 2. Second Alert (Or Confirm) ---
    handler_confirm = lambda d: d.accept()
    page.on("dialog", handler_confirm)
    page.get_by_role("button", name="Click for JS Confirm").click()
    expect(page.locator("#result")).to_contain_text("You clicked: Ok")
    page.remove_listener("dialog", handler_confirm)

    # --- 3. Prompt (Requires text injection) ---
    # Use the button named "Click for JS Prompt" to match your data input text
    handler_prompt = lambda d: d.accept("My answer")
    page.on("dialog", handler_prompt)
    page.get_by_role("button", name="Click for JS Prompt").click()
    
    # Asserting the final web elements result
    expect(page.locator("#result")).to_contain_text("You entered: My answer")
    page.remove_listener("dialog", handler_prompt)

    context.close()
    browser.close()


# Exercise 6
# Go to https://the-internet.herokuapp.com/download
# Download a file
# Save it locally
# Print the suggested filename

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/download")
    print(page.title())
    with page.expect_download() as download_info:
        page.get_by_text("hark_eval.txt").click()
    download = download_info.value
    download.save_as("downloads/file.txt")
    context.close()
    browser.close()
    
# Exercise 7
# Print every network request:
# page.on(
#     "request",
#     lambda r: print(r.method, r.url)
# )

# Open any website and observe the requests.

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()
    
     # 1. Register the listener before navigating
    page.on("request", lambda r: print(f"[{r.method}] {r.url}"))
    
    # 2. Open a dynamic website with multiple asset requests
    page.goto("https://ycombinator.com")
    
    # Wait briefly to let background assets load
    page.wait_for_timeout(2000)

    context.close()
    browser.close()