"""Small reusable utilities shared by the test framework."""

import os
from decimal import Decimal


def parse_currency(text):
    """Convert a SauceDemo currency label such as 'Item total: $29.99'."""
    return Decimal(text.rsplit("$", 1)[1].strip())


def ensure_directory(path):
    """Create a directory if it does not already exist."""
    os.makedirs(path, exist_ok=True)
