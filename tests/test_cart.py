"""TC-CART: shopping-cart test cases."""

from pages.cart_page import CartPage


def test_cart_page_opens(cart_with_backpack):
    """TC-CART-001: opening the cart displays the cart page."""
    page = CartPage(cart_with_backpack)
    assert "/cart.html" in cart_with_backpack.current_url
    assert len(page.find_all_visible(page.ITEMS)) == 1


def test_selected_product_is_displayed(cart_with_backpack):
    """TC-CART-002: the selected product name is displayed in the cart."""
    assert "Sauce Labs Backpack" in CartPage(cart_with_backpack).get_item_names()


def test_selected_product_price_is_displayed(cart_with_backpack):
    """TC-CART-003: the selected product price is displayed correctly."""
    assert "$29.99" in CartPage(cart_with_backpack).get_item_prices()


def test_remove_product_from_cart(cart_with_backpack):
    """TC-CART-004: removing a cart item leaves the cart empty."""
    page = CartPage(cart_with_backpack)
    page.remove("sauce-labs-backpack")
    assert len(cart_with_backpack.find_elements(*page.ITEMS)) == 0


def test_remove_all_products(inventory_page):
    """TC-CART-005: remove every selected product and verify an empty cart."""
    for product_id in ("sauce-labs-backpack", "sauce-labs-bike-light",
                       "sauce-labs-bolt-t-shirt"):
        inventory_page.add_to_cart(product_id)
    inventory_page.open_cart()
    cart = CartPage(inventory_page.driver)
    for product_id in ("sauce-labs-backpack", "sauce-labs-bike-light",
                       "sauce-labs-bolt-t-shirt"):
        cart.remove(product_id)
    assert len(inventory_page.driver.find_elements(*cart.ITEMS)) == 0


def test_continue_shopping_returns_to_inventory(cart_with_backpack):
    """TC-CART-006: Continue Shopping returns to the inventory."""
    page = CartPage(cart_with_backpack)
    page.continue_shopping()
    assert "/inventory.html" in cart_with_backpack.current_url


def test_checkout_opens_checkout_information(cart_with_backpack):
    """TC-CART-007: Checkout opens the customer-information page."""
    page = CartPage(cart_with_backpack)
    page.checkout()
    assert "/checkout-step-one.html" in cart_with_backpack.current_url
