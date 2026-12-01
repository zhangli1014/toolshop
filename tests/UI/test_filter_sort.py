"""Category filter and price sorting on the home page."""
import allure
import pytest
from playwright.sync_api import expect

pytestmark = [allure.feature("Filter and sort")]

CATEGORY = "Pliers"


@pytest.mark.smoke
def test_category_filter_shows_only_selected_category(home_page):
    home_page.select_category(CATEGORY)

    ids = home_page.product_ids()
    assert ids, f"No products shown after selecting {CATEGORY!r}"

    detail = home_page.detail_page()
    for product_id in ids:
        detail.goto_product(product_id)
        expect(detail.category_badge()).to_have_text(CATEGORY)


@pytest.mark.smoke
def test_sort_by_price_low_to_high(home_page):
    home_page.sort_by("price,asc")

    prices = home_page.product_prices()
    assert len(prices) >= 2, "Need at least two products to check the order"
    assert prices == sorted(prices), f"Prices are not ascending: {prices}"
