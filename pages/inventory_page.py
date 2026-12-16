"""Page object for the SauceDemo product inventory."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def add_to_cart(self, product_id):
        self.click((By.ID, f"add-to-cart-{product_id}"))

    def remove_from_cart(self, product_id):
        self.click((By.ID, f"remove-{product_id}"))

    def get_cart_count(self):
        if not self.is_visible(self.CART_BADGE):
            return 0
        return int(self.get_text(self.CART_BADGE))

    def get_product_names(self):
        return [element.text for element in self.find_all_visible(self.ITEM_NAMES)]

    def get_product_prices(self):
        return [element.text for element in self.find_all_visible(self.ITEM_PRICES)]

    def sort_by(self, value):
        dropdown = self.find_visible(self.SORT_DROPDOWN)
        Select(dropdown).select_by_value(value)

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
