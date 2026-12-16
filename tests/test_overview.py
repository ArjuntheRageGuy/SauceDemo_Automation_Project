"""TC-OVR: checkout-overview test cases."""

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.overview_page import OverviewPage


@pytest.fixture
def overview_page(cart_with_backpack):
    """Reach checkout overview with a single known cart item."""
    CartPage(cart_with_backpack).checkout()
    checkout = CheckoutPage(cart_with_backpack)
    checkout.enter_customer_information("Arjun", "Rafon", "1234")
    checkout.continue_checkout()
    return OverviewPage(cart_with_backpack)


def test_overview_displays_selected_item(overview_page):
    """TC-OVR-001: checkout overview contains the selected item."""
    assert "Sauce Labs Backpack" in overview_page.get_item_names()


def test_overview_subtotal(overview_page):
    """TC-OVR-002: verify the item subtotal."""
    assert overview_page.get_subtotal() == "Item total: $29.99"


def test_overview_tax(overview_page):
    """TC-OVR-003: verify the tax is calculated and displayed."""
    assert overview_page.get_tax() == "Tax: $2.40"


def test_overview_final_total(overview_page):
    """TC-OVR-004: verify subtotal plus tax equals final total."""
    subtotal = float(overview_page.get_subtotal().split("$", 1)[1])
    tax = float(overview_page.get_tax().split("$", 1)[1])
    total_text = overview_page.get_total().split("$", 1)[1]
    assert float(total_text) == pytest.approx(subtotal + tax)


def test_cancel_returns_to_inventory(overview_page):
    """TC-OVR-005: Cancel returns to the inventory page."""
    overview_page.cancel()
    assert "/inventory.html" in overview_page.driver.current_url


def test_finish_completes_order(overview_page):
    """TC-OVR-006: Finish opens the order-completion page."""
    overview_page.finish()
    assert "/checkout-complete.html" in overview_page.driver.current_url
