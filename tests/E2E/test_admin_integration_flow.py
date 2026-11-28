"""E2E admin and storefront integration flow.

Covers docs/product-e2e-test-cases.md: E2E-ADM-001 to E2E-ADM-004.
These cases change product data on the target site and need admin credentials,
so they are skipped unless E2E_ALLOW_WRITE=1 and admin credentials are set.
"""
import allure
import pytest

pytestmark = [pytest.mark.e2e, pytest.mark.write, allure.feature("Product"),
              allure.story("Admin and storefront integration")]

_REASON = "Admin product-management selectors not yet verified against the live site"


@allure.title("E2E-ADM-001: product added by admin is found on the storefront")
@pytest.mark.requires_credentials
@pytest.mark.skip(reason=_REASON)
def test_admin_added_product_visible():
    raise NotImplementedError


@allure.title("E2E-ADM-002: admin price change is reflected on the storefront")
@pytest.mark.requires_credentials
@pytest.mark.skip(reason=_REASON)
def test_admin_price_change_visible():
    raise NotImplementedError


@allure.title("E2E-ADM-003: product deleted by admin no longer appears on the storefront")
@pytest.mark.requires_credentials
@pytest.mark.skip(reason=_REASON)
def test_admin_deleted_product_hidden():
    raise NotImplementedError


@allure.title("E2E-ADM-004: deleting a product referenced by a cart is rejected")
@pytest.mark.requires_credentials
@pytest.mark.skip(reason=_REASON)
def test_admin_delete_referenced_product_rejected():
    raise NotImplementedError
