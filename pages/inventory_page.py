# Methods:

# verify_loaded()

# add_backpack()

# add_bike_light()

# go_to_cart()

from playwright.sync_api import page, expect

class inventory_page:
    def __init__(self, page:page):
        self.page = page
        self.page_title = page.get_by_text(
            "Products",
            exact=True
        )
        self.add_backpack = page.locator("#add-to-cart-sauce-labs-backpack")
        self.add_bike_light = page.locator("#add-to-cart-sauce-labs-bike-light")
        self.go_to_cart = page.locator("#shopping-cart-badge")
        
    def verify_loaded(self):
        expect(self.page).to_have_url("https://www.saucedemo.com/inventory.html")
        expect(self.page_title).to_be_visible()
        page.wait_for_load_state("load")
        
    def add_backpack(self):
        self.add_backpack.click()
        
    def add_bike_light(self):
        self.add_bike_light.click()
    
    def go_to_cart(self):  
        self.go_to_cart.click()
            
            
        
    