# Phase 3 Practice Exercises
# Use a public practice site such as https://demoqa.com/automation-practice-form or https://the-internet.herokuapp.com and automate the following:
# Exercise 1 – Text Inputs
# Fill first name
# Fill last name
# Fill email
# Clear one field and enter a different value

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://demoqa.com/automation-practice-form")
    page.get_by_placeholder("First Name").fill("John")
    page.get_by_placeholder("Last Name").fill("Doe")
    page.get_by_placeholder("Email").fill("example@gmail.com")
    page.get_by_placeholder("First Name").clear()
    page.get_by_placeholder("First Name").fill("Jane")
# Exercise 2 – Keyboard
# Press Tab
# Press Enter
# Press Escape
# Use Control+A followed by Backspace

    page.get_by_placeholder("First Name").press("Tab")
    page.get_by_placeholder("Last Name").press("Enter")
    page.get_by_placeholder("Email").press("Escape")
    page.get_by_placeholder("Email").press("Control+A")
    page.get_by_placeholder("Email").press("Backspace")
    

# Exercise 3 – Checkboxes
# Select two checkboxes
# Verify they are checked
# Uncheck one
# Verify the updated state
    page.get_by_label("Sports").check()
    page.get_by_label("Reading").check()
    expect(page.get_by_label("Sports")).to_be_checked()
    expect(page.get_by_label("Reading")).to_be_checked()
    page.get_by_label("Sports").uncheck()
    expect(page.get_by_label("Sports")).not_to_be_checked()
# Exercise 4 – Radio Buttons
# Select different radio options
# Verify the selected choice
    page.get_by_label("Male").check()
    expect(page.get_by_label("Male")).to_be_checked()
    page.get_by_label("Female").check()
    expect(page.get_by_label("Female")).to_be_checked()
    page.get_by_placeholder("Mobile Number").fill("1234567890")
# Exercise 5 – Dropdown
# Select by visible label
# Select by value
# Select by index
    # page.locator("#state").click()

    # page.get_by_text("NCR").click()

    page.get_by_placeholder("Select State").click()
    page.get_by_label("NCR").check()
    print("Selected State:")
    print(page.get_by_placeholder("Select State").text_content())
    page.get_by_placeholder("Select City").click()
    page.get_by_label("Lucknow").check()
    print("Selected City:")
    print(page.get_by_placeholder("Select City").text_content())
 
    
# Exercise 6 – File Upload
# Upload a file
# Verify the uploaded filename is displayed
    page.locator("#uploadPicture").set_input_files("input/test.jpeg")
    expect(page.locator("#uploaded-files")).to_contain_text("test.jpeg")
    
# Exercise 9 – Form Submission
# Complete an entire registration form
# Submit it
# Verify the success message or resulting page
    page.get_by_role("button", name="Submit")
    expect(page.locator("#example-modal-sizes-title-lg")).to_have_text( "Thanks for submitting the form")

    
# Exercise 7 – Mouse Actions
# Hover over a menu
# Click a submenu item
# Perform a double-click
# Perform a right-click (if the site supports it)
    page.goto("https://demoqa.com/buttons")
    button = page.get_by_role("button",name="Double Click Me")
    button.hover()
    button.dblclick()
    page.locator("#rightClickBtn").click(button="right")

# Exercise 8 – Drag and Drop
# Drag one element onto another
# Verify the result text changes
    page.goto("https://demoqa.com/droppable")
    source = page.locator("#draggable")
    target = page.locator("#droppable")
    source.drag_to(target)
    expect(page.get_by_placeholder("Dropped")).to_contain_text("Dropped!")
    context.close()
    browser.close()





