"""E2E favorites flow.

Covers docs/product-e2e-test-cases.md: E2E-FAV-001 and E2E-FAV-002.
"""
import allure
import pytest

from .pages.product_detail_page import ADDED_TO_FAVORITES, UNAUTHORIZED_FAVORITE

pytestmark = [pytest.mark.e2e, allure.feature("Product"), allure.story("Favorites flow")]


@allure.title("E2E-FAV-001a: guest cannot favorite a product")
@allure.severity(allure.severity_level.NORMAL)
def test_guest_favorite_rejected(home, detail):
    home.open()
    home.open_first_product()
    detail.click_add_to_favorites()
    detail.expect_message(UNAUTHORIZED_FAVORITE)


@allure.title("E2E-FAV-001b: signed-in customer can favorite a product")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.requires_credentials
def test_logged_in_favorite_added(home, detail, login, customer_credentials):
    email, password = customer_credentials
    login.open_sign_in()
    login.login(email, password)
    assert login.error_text() == "", f"Sign-in failed: {login.error_text()}"

    home.open()
    home.open_first_product()
    detail.click_add_to_favorites()
    detail.expect_message(ADDED_TO_FAVORITES)


@allure.title("E2E-FAV-002: remove a product from the favorites list")
@allure.severity(allure.severity_level.MINOR)
@pytest.mark.requires_credentials
@pytest.mark.skip(reason="Favorites list page and remove control not yet verified")
def test_remove_from_favorites(customer_credentials):
    raise NotImplementedError
