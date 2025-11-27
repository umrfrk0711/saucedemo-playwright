import pytest
from dotenv import load_dotenv
import os
from pathlib import Path
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

# Load .env file from project root
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

@pytest.mark.regression
def test_buy_two_most_expensive_items(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    checkout_page = CheckoutPage(page)

    # Debug: Print loaded credentials
    username = os.getenv("SAUCE_USERNAME")
    password = os.getenv("PASSWORD")
    print(f"Using credentials - Username: {username}, Password: {password}")

    login_page.load()
    login_page.login(username, password)

    inventory_page.add_two_most_expensive_items()
    inventory_page.go_to_cart()

    checkout_page.checkout()
    checkout_page.fill_information(
        os.getenv("FIRST_NAME"),
        os.getenv("LAST_NAME"),
        os.getenv("ZIP")
    )
    checkout_page.finish()