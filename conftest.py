"""Shared browser and screenshot fixtures for the test suite."""

import os
import uuid
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.config import BASE_URL, PASSWORD, STANDARD_USER
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    """Choose a fresh numbered HTML report path for each Pytest run."""
    if not config.getoption("htmlpath") or hasattr(config, "workerinput"):
        return

    reports_dir = Path(config.rootpath) / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    report_path = reports_dir / "test_report.html"
    report_number = 2

    while report_path.exists():
        report_path = reports_dir / f"test_report_{report_number}.html"
        report_number += 1

    # pytest-html reads this option during its configure hook.
    config.option.htmlpath = str(report_path)


@pytest.fixture
def driver():
    # Start Chrome with a clean session and no implicit waits.
    options = Options()
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )

    # Headless execution is optional; set SAUCEDEMO_HEADLESS=1 in CI.
    if os.getenv("SAUCEDEMO_HEADLESS") == "1":
        options.add_argument("--headless=new")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)
    browser.get(BASE_URL)
    yield browser
    browser.quit()


@pytest.fixture
def login_page(driver):
    # One reusable LoginPage instance for tests that cover authentication.
    page = LoginPage(driver)
    page.open()
    return page


@pytest.fixture
def inventory_page(driver):
    # Arrange the inventory state once, before each inventory test begins.
    login = LoginPage(driver)
    login.open()
    login.login(STANDARD_USER, PASSWORD)
    login.wait_for_url_contains("inventory.html")
    return InventoryPage(driver)


@pytest.fixture
def cart_with_backpack(driver):
    # Create a known cart state for focused shopping-cart tests.
    login = LoginPage(driver)
    login.open()
    login.login(STANDARD_USER, PASSWORD)
    login.wait_for_url_contains("inventory.html")
    inventory = InventoryPage(driver)
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.open_cart()
    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture a unique screenshot when a test fails."""
    outcome = yield
    report = outcome.get_result()

    if report.failed and report.when in ("setup", "call"):
        browser = item.funcargs.get("driver")
        if browser is None:
            browser = item.funcargs.get("cart_with_backpack")
        if browser is not None:
            os.makedirs("screenshots", exist_ok=True)
            worker = os.getenv("PYTEST_XDIST_WORKER", "master")
            filename = f"screenshots/{worker}_{item.name}_{uuid.uuid4().hex[:8]}.png"
            browser.save_screenshot(filename)
