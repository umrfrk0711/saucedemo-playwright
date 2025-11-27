from playwright.sync_api import Page
from .base_page import BasePage

class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    def load(self):
        self.page.goto(self.URL)

    def login(self, username: str, password: str):
        self.page.fill("#user-name", username)
        self.page.fill("#password", password)
        self.page.click("#login-button")