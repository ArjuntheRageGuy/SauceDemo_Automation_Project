"""Observation tests for SauceDemo accounts with special behavior."""

import pytest

from config.config import PASSWORD
from pages.login_page import LoginPage


@pytest.mark.parametrize(
    ("username", "test_id"),
    [
        ("problem_user", "TC-SPECIAL-001"),
        ("performance_glitch_user", "TC-SPECIAL-002"),
        ("error_user", "TC-SPECIAL-003"),
        ("visual_user", "TC-SPECIAL-004"),
    ],
)
def test_special_account_inventory_access(login_page, username, test_id):
    """Record that the account can reach inventory; follow-up tests record anomalies."""
    login_page.login(username, PASSWORD)
    login_page.wait_for_url_contains("inventory.html")
    assert "/inventory.html" in login_page.driver.current_url
