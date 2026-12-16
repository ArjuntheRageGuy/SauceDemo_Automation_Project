"""Shared Selenium operations used by every page object."""

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Provides explicit-wait helpers instead of fixed time.sleep() calls."""

    def __init__(self, driver, timeout=10): # "_init_" = constructor that runs automatically when an object is created. "self" = referring to the current object instance. "driver" = Selenium WebDriver, the one used in here is Google Chrome. "timeout=10" = default waiting time is 10 seconds unless another value is provided. It's kinda like WebDriverWait but different, I guess. Runs automatically when the class object is created. | It runs when you create the object. It accepts a Selenium "driver" and an optional "timeout" that defaults to 10 seconds.
        self.driver = driver # stores the WebDriver in the object so other methods can use it, or in other words, it saves the browser driver instead. | It stores the browser driver on the object, so its methods can use it.
        self.wait = WebDriverWait(driver, timeout) # It creates a Selenium WebDriverWait object and tells Selenium, "Wait up to 'timeout' seconds for a condition to become true before raising an error." Creates a reusable wait helper that waits up to 10 seconds for elements or conditions. | It creates a Selenium explicit-wait helper. Other methods can use it to wait up to the timeout for something on the page, such as an element to become visible.

    def open(self, url): # "open" = a method that navigates the browser to the URL you provide: "def open (self, url):" = defines the method, with the "url" being the address to open.
        self.driver.get(url) # tells Selenium's browser driver to go to that address.

    def find_visible(self, locator): # find_visible =  it waits for an element to become visible, then returns that element. | "locator" = tells Selenium how to find it, such as (By.ID, "username").
        return self.wait.until(EC.visibility_of_element_located(locator)) # "self.wait.until(...)" = keeps checking until the condition is met, up to the configured timeout. | "EC.visibility_of_element_located(locator)" = describes the condition, that being that the element exists and is visible.

    def find_all_visible(self, locator):
        self.wait.until(EC.visibility_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def wait_for_url_contains(self, text):
        self.wait.until(EC.url_contains(text))

    def get_text(self, locator):
        return self.find_visible(locator).text

    def is_visible(self, locator):
        try:
            return self.find_visible(locator).is_displayed()
        except TimeoutException:
            return False
