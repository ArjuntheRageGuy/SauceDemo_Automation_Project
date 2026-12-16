"""Page object for checkout overview and order completion."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OverviewPage(BasePage):
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    CANCEL = (By.ID, "cancel")
    FINISH = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    BACK_HOME = (By.ID, "back-to-products")

    def get_item_names(self):
        return [element.text for element in self.find_all_visible(self.ITEM_NAMES)]

    def get_subtotal(self):
        return self.get_text(self.SUBTOTAL)

    def get_tax(self):
        return self.get_text(self.TAX)

    def get_total(self):
        return self.get_text(self.TOTAL)

    def cancel(self):
        self.click(self.CANCEL)

    def finish(self):
        self.click(self.FINISH)

    def back_home(self):
        self.click(self.BACK_HOME)
