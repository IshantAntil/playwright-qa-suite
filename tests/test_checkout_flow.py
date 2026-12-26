import os
import pytest
from playwright.sync_api import expect
from pages import CartPage, CheckoutPage, InventoryPage, LoginPage

USER = os.environ.get("DEMO_USER", "standard_user")
PASSWORD = os.environ.get("DEMO_PASSWORD", "secret_sauce")


@pytest.fixture()
def logged_in(page):
    login = LoginPage(page)
    login.goto()
    login.login(USER, PASSWORD)
    expect(page.get_by_text("Products")).to_be_visible()
    return page


def test_invalid_login_shows_error(page):
    login = LoginPage(page)
    login.goto()
    login.login(USER, "wrong-password")
    expect(login.error).to_be_visible()


def test_add_to_cart_updates_badge(logged_in):
    inventory = InventoryPage(logged_in)
    inventory.add_first_item()
    expect(inventory.cart_badge).to_have_text("1")


def test_sort_by_price_low_to_high(logged_in):
    inventory = InventoryPage(logged_in)
    inventory.sort.select_option("lohi")
    assert inventory.prices() == sorted(inventory.prices())


def test_checkout_happy_path(logged_in):
    inventory = InventoryPage(logged_in)
    inventory.add_first_item()
    inventory.open_cart()
    CartPage(logged_in).checkout()
    checkout = CheckoutPage(logged_in)
    checkout.fill_details("Ishant", "Test", "L6P 1A1")
    assert checkout.total() > 0
    checkout.finish()
