"""Cart behaviour: adding items, removing items, and the empty-cart state."""
import re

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


@pytest.mark.smoke
def test_removing_item_updates_total(home_page, cart_page):
    home_page.add_product_to_cart(1)
    home_page.add_product_to_cart(2)

    cart_page.open_cart()
    expect(cart_page.item_rows()).to_have_count(2)
    line_prices = cart_page.line_prices()
    expected_total = round(sum(line_prices[1:]), 2)

    cart_page.remove_item(0)

    expect(cart_page.item_rows()).to_have_count(1)
    expect(cart_page.total_locator()).to_have_text(re.compile(re.escape(f"${expected_total:.2f}")))


@pytest.mark.smoke
def test_empty_cart_shows_message(home_page, cart_page):
    home_page.add_product_to_cart(1)

    cart_page.open_cart()
    cart_page.remove_item(0)

    expect(cart_page.item_rows()).to_have_count(0)
    expect(cart_page.empty_message()).to_be_visible()
