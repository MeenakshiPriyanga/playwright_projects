Phase 5 Practice Project

Use https://www.saucedemo.com

Build:

login_page.py

Methods:

open()

login()
inventory_page.py

Methods:

verify_loaded()

add_backpack()

add_bike_light()

go_to_cart()
cart_page.py

Methods:

verify_product()

checkout()
checkout_page.py

Methods:

fill_information()

continue_checkout()

finish()

verify_success()
Test

Write one clean test:

login = LoginPage(page)

inventory = login.login(
    "standard_user",
    "secret_sauce"
)

inventory.add_backpack()

cart = inventory.go_to_cart()

cart.verify_product("Sauce Labs Backpack")

checkout = cart.checkout()

checkout.fill_information(
    "John",
    "Doe",
    "600001"
)

checkout.finish()

checkout.verify_success()

Notice how the test reads like a business process, not a sequence of UI clicks.

