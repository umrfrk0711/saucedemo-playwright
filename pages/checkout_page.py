from playwright.sync_api import Page
from .base_page import BasePage

class CheckoutPage(BasePage):
    def checkout(self):
        self.page.click("text=Checkout")

    def fill_information(self, first_name, last_name, zip_code):
        self.page.fill("#first-name", first_name)
        self.page.fill("#last-name", last_name)
        self.page.fill("#postal-code", zip_code)
        self.page.click("input[type='submit']")

    def finish(self):
        self.page.click("text=Finish")
        assert self.page.text_content("h2") == "Thank you for your order!"