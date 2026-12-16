"""Page object for the shopping cart."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT = (By.ID, "checkout")

    def get_item_names(self):
        return [element.text for element in self.find_all_visible(self.ITEM_NAMES)]

    def get_item_prices(self):
        return [element.text for element in self.find_all_visible(self.ITEM_PRICES)]

    def remove(self, product_id):
        self.click((By.ID, f"remove-{product_id}"))

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)

    def checkout(self):
        self.click(self.CHECKOUT)
