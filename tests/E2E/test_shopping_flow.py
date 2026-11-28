"""E2E shopping flow: browse or search, open a product, add it to the cart.

Covers docs/product-e2e-test-cases.md: E2E-SHOP-001 to E2E-SHOP-004.
"""
import allure
import pytest

from .pages.product_detail_page import ProductDetailPage
from .utils import round_money

pytestmark = [pytest.mark.e2e, allure.feature("Product"), allure.story("Shopping flow")]


@allure.title("E2E-SHOP-001: browse, open detail, add to cart, verify in cart")
@allure.severity(allure.severity_level.CRITICAL)
def test_browse_add_to_cart(home, detail, cart):
    home.open()
    home.open_first_product()
    name = detail.product_nam   e()
    detail.add_to_cart()

    cart.open_cart()
    assert name in cart.item_titles(), f"'{name}' not found in cart"
    assert cart.item_quantities() == [1]


@allure.title("E2E-SHOP-002: search for a product, add it to cart")
@allure.severity(allure.severity_level.CRITICAL)
def test_search_add_to_cart(home, detail, cart):
    keyword = "Pliers"
    home.open()
    home.search(keyword)
    names = home.product_names()
    assert names, f"Search for '{keyword}' returned no products"
    assert any(keyword.lower() in n.lower() for n in names), "No result name contains the keyword"

    home.open_first_product()
    name = detail.product_name()
    detail.add_to_cart()

    cart.open_cart()
    assert name in cart.item_titles()


@allure.title("E2E-SHOP-003: filter by category and brand, add product with quantity 2")
@allure.severity(allure.severity_level.NORMAL)
def test_filter_then_add_with_quantity(home, detail, cart):
    home.open()
    home.select_first_category()
    home.select_first_brand()
    assert home.product_cards().count() > 0, "Category and brand filter returned no products"

    home.open_first_product()
    name = detail.product_name()
    detail.set_quantity(2)
    detail.add_to_cart()

    cart.open_cart()
    assert name in cart.item_titles()
    index = cart.item_titles().index(name)
    assert cart.item_quantities()[index] == 2


@allure.title("E2E-SHOP-004: out-of-stock product cannot be added to cart")
@allure.severity(allure.severity_level.NORMAL)
def test_out_of_stock_cannot_be_added(home, detail, cart):
    home.open()
    out_of_stock = home.out_of_stock_cards()
    if out_of_stock.count() == 0:
        pytest.skip("No out-of-stock product in the catalog right now")

    out_of_stock.first.click()
    detail.page.wait_for_load_state("networkidle")
    assert not detail.add_to_cart_enabled(), "Add to cart should be disabled for out-of-stock product"

    cart.open_cart()
    assert cart.item_titles() == []
