from playwright.sync_api import Page
from .base_page import BasePage

class InventoryPage(BasePage):
    def add_two_most_expensive_items(self):
        # Wait for inventory page to load
        self.page.wait_for_selector("select[data-test='product-sort-container']")
        
        # Sort by price high → low and add first two
        self.page.click("select[data-test='product-sort-container']")
        self.page.select_option("select[data-test='product-sort-container']", "hilo")
        
        # Wait for items to be sorted
        self.page.wait_for_timeout(1000)
        
        # Add first two items
        self.page.click(".inventory_item >> nth=0 >> .btn_inventory")
        self.page.click(".inventory_item >> nth=1 >> .btn_inventory")

    def go_to_cart(self):
        self.page.click(".shopping_cart_link")