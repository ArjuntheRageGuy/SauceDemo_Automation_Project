"""TC-PROD: product inventory test cases."""

import pytest


EXPECTED_NAMES = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket",
    "Sauce Labs Onesie",
    "Test.allTheThings() T-Shirt (Red)",
]


def test_inventory_page_loads(inventory_page):
    """TC-PROD-001: inventory page title must be visible."""
    assert inventory_page.get_text(inventory_page.TITLE) == "Products"


def test_inventory_has_six_products(inventory_page):
    """TC-PROD-002: the inventory must contain six products."""
    assert len(inventory_page.find_all_visible(inventory_page.ITEMS)) == 6


def test_inventory_product_names(inventory_page):
    """TC-PROD-003: all expected product names must be visible."""
    assert inventory_page.get_product_names() == EXPECTED_NAMES


def test_inventory_product_prices(inventory_page):
    """TC-PROD-004: all expected product prices must be visible."""
    assert inventory_page.get_product_prices() == [
        "$29.99", "$9.99", "$15.99", "$49.99", "$7.99", "$15.99"
    ]


def test_add_one_product_updates_badge(inventory_page):
    """TC-PROD-005: adding one product updates the cart badge to 1."""
    inventory_page.add_to_cart("sauce-labs-backpack")
    assert inventory_page.get_cart_count() == 1


def test_add_multiple_products_updates_badge(inventory_page):
    """TC-PROD-006: adding multiple products reflects the selected quantity."""
    for product_id in ("sauce-labs-backpack", "sauce-labs-bike-light",
                       "sauce-labs-bolt-t-shirt"):
        inventory_page.add_to_cart(product_id)
    assert inventory_page.get_cart_count() == 3


def test_remove_product_updates_badge(inventory_page):
    """TC-PROD-007: removing a product decreases the cart badge."""
    inventory_page.add_to_cart("sauce-labs-backpack")
    inventory_page.remove_from_cart("sauce-labs-backpack")
    assert inventory_page.get_cart_count() == 0


@pytest.mark.parametrize(
    ("sort_value", "expected_names"),
    [
        ("az", sorted(EXPECTED_NAMES)),
        ("za", sorted(EXPECTED_NAMES, reverse=True)),
        ("lohi", [
            "Sauce Labs Onesie",
            "Sauce Labs Bike Light",
            "Sauce Labs Bolt T-Shirt",
            "Test.allTheThings() T-Shirt (Red)",
            "Sauce Labs Backpack",
            "Sauce Labs Fleece Jacket",
        ]),
        ("hilo", [
            "Sauce Labs Fleece Jacket",
            "Sauce Labs Backpack",
            "Sauce Labs Bolt T-Shirt",
            "Test.allTheThings() T-Shirt (Red)",
            "Sauce Labs Bike Light",
            "Sauce Labs Onesie",
        ]),
    ],
    ids=["TC-PROD-008-AZ", "TC-PROD-009-ZA",
         "TC-PROD-010-PRICE-LOW", "TC-PROD-011-PRICE-HIGH"],
)
def test_inventory_sorting(inventory_page, sort_value, expected_names):
    """TC-PROD-008 to 011: verify every supported sort order."""
    inventory_page.sort_by(sort_value)
    assert inventory_page.get_product_names() == expected_names
