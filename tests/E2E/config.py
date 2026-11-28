"""Runtime settings for the E2E suite, read from environment variables.

No credentials are stored in the repository. Tests that need a login are
skipped unless the matching variables are set.
"""
import os

CUSTOMER_EMAIL = os.getenv("E2E_CUSTOMER_EMAIL")
CUSTOMER_PASSWORD = os.getenv("E2E_CUSTOMER_PASSWORD")
ADMIN_EMAIL = os.getenv("E2E_ADMIN_EMAIL")
ADMIN_PASSWORD = os.getenv("E2E_ADMIN_PASSWORD")

# Tests that create or change data on the target site run only when this is "1".
ALLOW_WRITE = os.getenv("E2E_ALLOW_WRITE") == "1"
