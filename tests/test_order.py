"""TC-ORD: order-completion and logout test cases."""

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage


@pytest.fixture
def completed_overview(cart_with_backpack):
    """Reach checkout overview for order and logout scenarios."""
    CartPage(cart_with_backpack).checkout()
    checkout = CheckoutPage(cart_with_backpack)
    checkout.enter_customer_information("Arjun", "Rafon", "1234")
    checkout.continue_checkout()
    return OverviewPage(cart_with_backpack)


def test_successful_transaction(completed_overview):
    """TC-ORD-001: finishing an order displays the confirmation page."""
    completed_overview.finish()
    assert "/checkout-complete.html" in completed_overview.driver.current_url


def test_success_message(completed_overview):
    """TC-ORD-002: verify the confirmation heading and message."""
    completed_overview.finish()
    assert completed_overview.get_text(completed_overview.COMPLETE_HEADER) == (
        "Thank you for your order!"
    )
    assert "dispatched" in completed_overview.get_text(completed_overview.COMPLETE_TEXT)


def test_back_to_products(completed_overview):
    """TC-ORD-003: Back Home returns to inventory."""
    completed_overview.finish()
    completed_overview.back_home()
    assert "/inventory.html" in completed_overview.driver.current_url


def test_logout_from_application(inventory_page):
    """TC-ORD-004: logout returns the browser to the login page."""
    inventory_page.logout()
    assert inventory_page.driver.current_url.rstrip("/") == "https://www.saucedemo.com"


def test_inventory_requires_login_after_logout(inventory_page):
    """TC-ORD-005: direct inventory access is denied after logout."""
    inventory_page.logout()
    inventory_page.driver.get("https://www.saucedemo.com/inventory.html")
    assert "/inventory.html" not in inventory_page.driver.current_url
