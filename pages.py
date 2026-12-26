"""Page objects for a demo e-commerce store (BASE_URL configurable)."""
import os
import re
from playwright.sync_api import Page, expect

BASE_URL = os.environ.get("BASE_URL", "https://www.saucedemo.com")


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error = page.locator('[data-test="error"]')

    def goto(self):
        self.page.goto(BASE_URL)

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.items = page.locator('[data-test="inventory-item"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.sort = page.locator('[data-test="product-sort-container"]')

    def add_first_item(self):
        self.items.first.get_by_role("button", name="Add to cart").click()

    def open_cart(self):
        self.page.locator('[data-test="shopping-cart-link"]').click()

    def prices(self):
        texts = self.page.locator('[data-test="inventory-item-price"]').all_inner_texts()
        return [float(t.replace("$", "")) for t in texts]


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.items = page.locator('[data-test="inventory-item"]')

    def checkout(self):
        self.page.get_by_role("button", name="Checkout").click()


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page

    def fill_details(self, first, last, postcode):
        self.page.get_by_placeholder("First Name").fill(first)
        self.page.get_by_placeholder("Last Name").fill(last)
        self.page.get_by_placeholder("Zip/Postal Code").fill(postcode)
        self.page.get_by_role("button", name="Continue").click()

    def total(self):
        text = self.page.locator('[data-test="total-label"]').inner_text()
        return float(re.search(r"[\d.]+$", text).group())

    def finish(self):
        self.page.get_by_role("button", name="Finish").click()
        expect(self.page.get_by_text("Thank you for your order!")).to_be_visible()
