Excellent. Since you're already experienced with Selenium, I'll teach Playwright from an **automation engineer's perspective**, explaining **what changed from Selenium**, **why Playwright does it differently**, and **best practices**.

---

# Phase 1 – Playwright Fundamentals (Python)

> Goal: Understand the architecture of Playwright before writing automation.

**Duration:** 2–3 days

---

# Module 1.1 — What is Playwright?

Playwright is a **browser automation framework** developed by Microsoft.

It automates

* Chromium
* Chrome
* Edge
* Firefox
* Safari (WebKit)

using a **single API**.

Unlike Selenium, it does **not** depend on WebDriver.

---

## Selenium Architecture

```
Python Code
      │
      ▼
Selenium Client
      │
      ▼
WebDriver
      │
      ▼
ChromeDriver.exe
      │
      ▼
Chrome Browser
```

Problems:

* WebDriver communication
* Driver version mismatch
* Slower
* Manual waits
* Flaky tests

---

## Playwright Architecture

```
Python Code
      │
      ▼
Playwright API
      │
      ▼
Browser Protocol
      │
      ▼
Browser
```

No ChromeDriver.

No GeckoDriver.

No EdgeDriver.

Everything communicates directly with the browser.

Result

✅ Faster

✅ Stable

✅ Less flaky

---

# Selenium vs Playwright

| Selenium                  | Playwright       |
| ------------------------- | ---------------- |
| Needs ChromeDriver        | No driver        |
| Manual waits              | Auto waits       |
| WebDriver protocol        | Browser protocol |
| Slow                      | Fast             |
| Separate API for browsers | Same API         |
| Weak network mocking      | Built-in         |
| Weak API testing          | Built-in         |
| Weak tracing              | Built-in         |

---

# Why Playwright is Faster

Suppose a button appears after 2 seconds.

### Selenium

```python
driver.find_element(...)
```

Immediately searches.

Fails.

You write

```python
WebDriverWait(...)
```

---

### Playwright

```python
page.get_by_role(...).click()
```

Playwright internally waits

```
Element Exists?
↓

Visible?

↓

Stable?

↓

Enabled?

↓

Receives Click?

↓

Click
```

No explicit wait needed.

---

# Module 1.2 — Installation

---

## Create Virtual Environment

```
project/

venv/

tests/

```

Windows

```bash
python -m venv venv
```

Mac/Linux

```bash
python3 -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Mac

```bash
source venv/bin/activate
```

---

## Install Playwright

```bash
pip install playwright
```

---

Install browsers

```bash
playwright install
```

Downloads

* Chromium
* Firefox
* WebKit

---

Verify

```bash
playwright --version
```

---

Upgrade

```bash
pip install -U playwright
playwright install
```

---

# Folder Structure

Initially

```
PlaywrightProject/

tests/

venv/

requirements.txt

```

Later (recommended structure)

```
PlaywrightProject/

pages/

tests/

utils/

fixtures/

config/

data/

reports/

```

---

# Module 1.3 — Browser Engines

Playwright supports three engines.

---

## Chromium

Works with

* Chrome
* Edge
* Brave
* Opera

---

## Firefox

Native Firefox engine.

---

## WebKit

Safari engine.

Very useful for Mac compatibility.

---

Example

```python
browser = playwright.chromium.launch()
```

or

```python
browser = playwright.firefox.launch()
```

or

```python
browser = playwright.webkit.launch()
```

Same code.

Different browsers.

---

# Module 1.4 — Browser Lifecycle

Everything starts with

```
Playwright

↓

Browser

↓

Browser Context

↓

Page

↓

Website
```

This hierarchy is **the most important concept** in Playwright.

Let's understand each layer.

---

## 1. Playwright

Entry point.

```python
from playwright.sync_api import sync_playwright
```

Creates the Playwright engine.

---

## 2. Browser

Launches Chrome.

```python
browser = p.chromium.launch()
```

Think of it as opening Chrome itself.

---

## 3. Browser Context ⭐

Most important concept.

A Browser Context is like an **independent browser profile**.

Imagine Chrome has

```
Profile 1

Profile 2

Guest

Incognito
```

Each has

* cookies
* cache
* login
* storage

A Browser Context works the same way.

```
Browser

├── Context 1
│      ├── Page
│      ├── Page
│
├── Context 2
│      ├── Page
│
├── Context 3
```

Each context is isolated.

---

### Example

Customer logs in.

Admin logs in.

Both can run simultaneously.

```
Browser

↓

Context A
(Customer)

↓

Context B
(Admin)
```

Impossible using a single Selenium driver without multiple browser instances.

---

## 4. Page

Equivalent to a browser tab.

```
Browser

↓

Context

↓

Page
```

Create

```python
page = context.new_page()
```

Every action happens on a page.

---

# Module 1.5 — First Script

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    context = browser.new_context()

    page = context.new_page()

    page.goto("https://example.com")

    print(page.title())

    browser.close()
```

Execution flow

```
Start Playwright

↓

Launch Browser

↓

Create Context

↓

Create Page

↓

Open Website

↓

Do Actions

↓

Close Browser
```

---

# Understanding `with`

```python
with sync_playwright() as p:
```

Equivalent to

```
Open Playwright

↓

Execute

↓

Automatically Close
```

Similar to

```python
with open("file.txt") as f:
```

Resources are automatically cleaned up.

---

# Module 1.6 — Headless vs Headed

### Headed

```python
browser.launch(headless=False)
```

Opens browser.

Good for debugging.

---

### Headless

```python
browser.launch(headless=True)
```

No UI.

Much faster.

Used in CI/CD.

---

# Module 1.7 — Slow Motion

Useful while learning.

```python
browser.launch(
    headless=False,
    slow_mo=500
)
```

Every action waits

500 milliseconds.

Great for observing automation.

---

# Module 1.8 — Basic Navigation

Open page

```python
page.goto(url)
```

Reload

```python
page.reload()
```

Back

```python
page.go_back()
```

Forward

```python
page.go_forward()
```

Close page

```python
page.close()
```

---

# Module 1.9 — Basic Information

Current URL

```python
page.url
```

Title

```python
page.title()
```

Viewport

```python
page.viewport_size
```

HTML

```python
page.content()
```

---

# Module 1.10 — Screenshots

Whole page

```python
page.screenshot(path="page.png")
```

Full page

```python
page.screenshot(
    path="full.png",
    full_page=True
)
```

---

# Module 1.11 — PDF (Chromium only)

```python
page.pdf(path="report.pdf")
```

Useful for invoices and reports.

---

# Module 1.12 — Viewport

Default

```
1280 × 720
```

Custom

```python
context = browser.new_context(
    viewport={
        "width":1920,
        "height":1080
    }
)
```

---

# Module 1.13 — User Agent

```python
context = browser.new_context(
    user_agent="My Browser"
)
```

Useful for testing device/browser-specific behavior.

---

# Module 1.14 — Timeouts

Global timeout

```python
page.set_default_timeout(30000)
```

Navigation timeout

```python
page.set_default_navigation_timeout(60000)
```

---

# Module 1.15 — Sync vs Async

### Sync API

```python
page.goto(...)
page.click(...)
page.fill(...)
```

Simple and recommended for most test automation with `pytest`.

---

### Async API

```python
await page.goto(...)
await page.click(...)
```

Requires

```python
asyncio
```

Recommended when integrating with async applications or libraries.

---

# Module 1.16 — Common Launch Options

```python
browser = p.chromium.launch(
    headless=False,
    slow_mo=500,
    channel="chrome",
    args=["--start-maximized"]
)
```

Common options:

| Option           | Purpose                                               |
| ---------------- | ----------------------------------------------------- |
| `headless`       | Run with or without UI                                |
| `slow_mo`        | Slow actions for debugging                            |
| `channel`        | Use installed Chrome/Edge instead of bundled Chromium |
| `args`           | Pass browser startup flags                            |
| `downloads_path` | Specify download location (via context options)       |
| `timeout`        | Browser launch timeout                                |

---

# Module 1.17 — Common Mistakes (Especially for Selenium Users)

❌ Using `time.sleep()`

```python
time.sleep(5)
```

✅ Let Playwright's auto-wait handle most cases.

---

❌ Overusing XPath

```python
page.locator("//button")
```

Prefer semantic locators such as:

```python
page.get_by_role("button", name="Submit")
```

---

❌ Creating a new browser for every test

Better:

* Launch one browser.
* Create a new **browser context** for each test to ensure isolation and improve performance.

---

❌ Forgetting to close resources

Always close the context and browser, or use fixtures that handle cleanup automatically.

---

# Phase 1 Practice Exercises

1. Open `https://example.com` and print the title.
2. Launch Chromium, Firefox, and WebKit using the same script.
3. Run the script in both headless and headed modes.
4. Set a custom viewport to `1920 × 1080`.
5. Take a full-page screenshot.
6. Print the current URL and page title.
7. Create two browser contexts and navigate each to different websites.
8. Open two tabs within the same browser context.
9. Experiment with `slow_mo` values (250 ms, 500 ms, 1000 ms) and observe the behavior.
10. Modify the user agent and verify it on a browser information website.

## By the end of Phase 1, you should understand

* Playwright's architecture and why it differs from Selenium.
* The relationship between **Playwright → Browser → Browser Context → Page**.
* Browser launch options and lifecycle management.
* Headless vs. headed execution.
* Sync vs. async APIs.
* Basic navigation, screenshots, PDFs, viewports, and timeouts.
* Best practices that reduce flaky tests.

Once you're comfortable with these concepts, you're ready for **Phase 2: Locators and Auto-Waiting**, where you'll master Playwright's locator strategy, strict mode, assertions, and reliable element interactions—the biggest mindset shift for Selenium users.
