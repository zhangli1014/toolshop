"""E2E combination discount flow.

Covers docs/product-e2e-test-cases.md: E2E-DISC-001 to E2E-DISC-003.
"""
import allure
import pytest

from .utils import round_money

pytestmark = [pytest.mark.e2e, allure.feature("Product"), allure.story("Combination discount")]


@allure.title("E2E-DISC-001: 15% combination discount when cart has rental and non-rental items")
@allure.severity(allure.severity_level.CRITICAL)
def test_combination_discount_applied(home, rentals, detail, cart):
    home.open()
    home.open_first_product()
    detail.add_to_cart()

    rentals.open()
    rentals.open_first_product()
    detail.add_to_cart()

    cart.open_cart()
    subtotal = cart.subtotal()
    discount = cart.discount()
    assert discount is not None, "Combination discount row is missing from the cart"
    assert round_money(discount) == round_money(subtotal * 0.15)
    assert round_money(cart.total()) == round_money(subtotal - discount)


@allure.title("E2E-DISC-002: combination discount removed after all rental items are removed")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.skip(reason="Remove-from-cart control not yet verified on the live cart page")
def test_discount_removed_after_rental_removed(home, rentals, detail, cart):
    raise NotImplementedError


@allure.title("E2E-DISC-003: invoice shows the combination discount amount")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.write
@pytest.mark.skip(reason="Requires placing an order on the target site; not implemented yet")
def test_invoice_shows_discount(home, rentals, detail, cart):
    raise NotImplementedError
