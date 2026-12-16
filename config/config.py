"""Central configuration for the SauceDemo automation framework."""

import os


# The application URL is kept outside test code so it can be changed in one place.
BASE_URL = os.getenv("SAUCEDEMO_URL", "https://www.saucedemo.com/")

# Public SauceDemo credentials used by the test suite.
STANDARD_USER = "standard_user"
PASSWORD = "secret_sauce"
