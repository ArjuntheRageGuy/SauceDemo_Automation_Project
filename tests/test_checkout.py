"""TC-CHK: checkout-information test cases."""

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.fixture
def checkout_page(cart_with_backpack):
    """Put the browser on checkout step one with a known cart state."""
    cart = CartPage(cart_with_backpack)
    cart.checkout()
    return CheckoutPage(cart_with_backpack)


def test_valid_customer_information(checkout_page):
    """TC-CHK-001: valid customer information proceeds to overview."""
    checkout_page.enter_customer_information("Arjun", "Rafon", "1234")
    checkout_page.continue_checkout()
    checkout_page.wait_for_url_contains("checkout-step-two.html")
    assert "/checkout-step-two.html" in checkout_page.driver.current_url


@pytest.mark.parametrize(
    ("first_name", "last_name", "postal_code", "expected_error"),
    [
        ("", "Rafon", "1234", "First Name is required"),
        ("Arjun", "", "1234", "Last Name is required"),
        ("Arjun", "Rafon", "", "Postal Code is required"),
        ("", "", "", "First Name is required"),
    ],
    ids=[
        "TC-CHK-002-empty-first-name",
        "TC-CHK-003-empty-last-name",
        "TC-CHK-004-empty-postal-code",
        "TC-CHK-005-all-empty",
    ],
)
def test_required_field_validation(
    checkout_page, first_name, last_name, postal_code, expected_error
):
    """TC-CHK-002 to 005: required checkout fields must be validated."""
    checkout_page.enter_customer_information(first_name, last_name, postal_code)
    checkout_page.continue_checkout()
    assert expected_error in checkout_page.get_error_message()


def test_numeric_postal_code_is_accepted(checkout_page):
    """TC-CHK-006: a numeric postal code is valid input."""
    checkout_page.enter_customer_information("Arjun", "Rafon", "1234")
    checkout_page.continue_checkout()
    assert "/checkout-step-two.html" in checkout_page.driver.current_url
