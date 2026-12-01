"""Checkout without signing in."""
import allure
import pytest
from playwright.sync_api import expect

pytestmark = [allure.feature("Checkout")]


@pytest.mark.smoke
def test_checkout_without_login_requires_sign_in(home_page, cart_page):
    home_page.add_product_to_cart(0)

    cart_page.open_cart()
    cart_page.proceed_to_checkout()

    # The live site shows the sign-in form as the second checkout step on /checkout
    # rather than navigating to /auth/login. The assertion checks the form itself.
    expect(cart_page.sign_in_email_field()).to_be_visible()
    expect(cart_page.sign_in_submit_button()).to_be_visible()
