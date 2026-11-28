"""E2E location-based discount flow.

Covers docs/product-e2e-test-cases.md: E2E-LOC-001 and E2E-LOC-002.
"""
import allure
import pytest

pytestmark = [pytest.mark.e2e, allure.feature("Product"), allure.story("Location discount")]

_REASON = (
    "Location discount source not verified: how the site detects the visitor's city "
    "and which discount applies must be confirmed first"
)


@allure.title("E2E-LOC-001: discount applied in cart when location matches a supported city")
@pytest.mark.skip(reason=_REASON)
def test_location_discount_applied():
    raise NotImplementedError


@allure.title("E2E-LOC-002: no discount when location is not supported")
@pytest.mark.skip(reason=_REASON)
def test_no_location_discount_for_unsupported_city():
    raise NotImplementedError
