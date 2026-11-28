"""E2E rental flow: choose a rental, set duration, add to cart.

Covers docs/product-e2e-test-cases.md: E2E-RENT-001.
"""
import allure
import pytest

from .utils import round_money

pytestmark = [pytest.mark.e2e, allure.feature("Product"), allure.story("Rental flow")]


@allure.title("E2E-RENT-001: rental duration total carries through to cart")
@allure.severity(allure.severity_level.CRITICAL)
def test_rental_duration_carried_to_cart(rentals, detail, cart):
    rentals.open()
    rentals.open_first_product()
    name = detail.product_name()
    hourly_rate = detail.rental_hourly_rate()

    total = detail.set_rental_hours(3)
    assert round_money(total) == round_money(hourly_rate * 3), (
        f"Total {total} does not equal hourly rate {hourly_rate} x 3"
    )

    detail.add_to_cart()

    cart.open_cart()
    assert name in cart.item_titles()
    assert cart.has_rental_item(), "Rental item is not marked as a rental in the cart"
    index = cart.item_titles().index(name)
    assert round_money(cart.line_prices()[index]) == round_money(total)
