"""TC-LOGIN: authentication and access-control test cases."""

import pytest
from selenium.webdriver.common.by import By

from config.config import PASSWORD
from pages.login_page import LoginPage


@pytest.mark.parametrize(
    ("username", "password", "expected"),
    [
        ("standard_user", PASSWORD, "inventory"),
        ("invalid_user", PASSWORD, "Username and password do not match"),
        ("standard_user", "wrong_password", "Username and password do not match"),
        ("", PASSWORD, "Username is required"),
        ("standard_user", "", "Password is required"),
        ("", "", "Username is required"),
        ("locked_out_user", PASSWORD, "Sorry, this user has been locked out"),
        ("problem_user", PASSWORD, "inventory"),
        ("performance_glitch_user", PASSWORD, "inventory"),
        ("error_user", PASSWORD, "inventory"),
        ("visual_user", PASSWORD, "inventory"),
    ],
    ids=[
        "TC-LOGIN-001-valid-standard",
        "TC-LOGIN-002-invalid-username",
        "TC-LOGIN-003-invalid-password",
        "TC-LOGIN-004-empty-username",
        "TC-LOGIN-005-empty-password",
        "TC-LOGIN-006-both-empty",
        "TC-LOGIN-007-locked-account",
        "TC-LOGIN-008-problem-account",
        "TC-LOGIN-009-glitch-account",
        "TC-LOGIN-010-error-account",
        "TC-LOGIN-011-visual-account",
    ],
)
def test_login_scenarios(login_page, username, password, expected):
    """Verify success redirects and negative scenarios show the expected error."""
    login_page.login(username, password)

    if expected == "inventory":
        login_page.wait_for_url_contains("inventory.html")
        assert "inventory.html" in login_page.driver.current_url
    else:
        assert expected in login_page.get_error_message()


def test_inventory_is_not_accessible_without_login(driver):
    """TC-LOGIN-012: direct access must redirect an unauthenticated user."""
    driver.get("https://www.saucedemo.com/inventory.html")
    login = LoginPage(driver)
    assert "inventory.html" not in driver.current_url
    assert login.is_visible(login.ERROR_MESSAGE)
