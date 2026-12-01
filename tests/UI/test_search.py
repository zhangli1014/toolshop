"""Search box smoke tests on the home page."""
import allure
import pytest
from playwright.sync_api import expect

from pages.base_page import PRODUCT_CARD

pytestmark = [allure.feature("Search")]


@pytest.mark.smoke
@pytest.mark.parametrize("keyword", ["Pliers", "Hammer", "Wrench"])
def test_search_results_contain_keyword(home_page, keyword: str):
    home_page.search(keyword)

    expect(home_page.page.locator(PRODUCT_CARD).first).to_be_visible()
    names = home_page.product_names()
    assert names, f"No products returned for {keyword!r}"
    for name in names:
        assert keyword.lower() in name.lower(), f"{name!r} does not contain {keyword!r}"


@pytest.mark.smoke
def test_search_with_no_match_shows_no_products(home_page):
    home_page.search("zzqxnomatch")

    expect(home_page.product_cards()).to_have_count(0)
