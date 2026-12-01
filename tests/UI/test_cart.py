"""Cart behaviour from the product detail page and the cart page."""
import allure
import pytest
from playwright.sync_api import expect

pytestmark = [allure.feature("Cart")]


@pytest.mark.smoke
def test_adding_one_product_increases_cart_count_by_one(home_page, cart_page):
    before = cart_page.badge_count()

    home_page.add_product_to_cart(0)

    expect(cart_page.badge()).to_have_text(str(before + 1))


@pytest.mark.smoke
def test_adding_two_products_total_equals_sum_of_prices(home_page, cart_page):
    price_a = home_page.add_product_to_cart(0)
    price_b = home_page.add_product_to_cart(1)

    cart_page.open_cart()
    expect(cart_page.total_locator()).to_be_visible()

    total = cart_page.total()
    assert round(total, 2) == round(price_a + price_b, 2), (
        f"Cart total {total} != {price_a} + {price_b}"
    )
