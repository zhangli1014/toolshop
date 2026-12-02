"""Cart page (served at /checkout), including the sign-in step."""
import re

import allure
from playwright.sync_api import Page

from .base_page import BasePage
from .utils import parse_money


class CartPage(BasePage):
    TITLE = "[data-test=product-title]"
    QUANTITY = "[data-test=product-quantity]"
    LINE_PRICE = "[data-test=line-price]"
    TOTAL = "[data-test=cart-total]"
    DISCOUNT = "[data-test=cart-discount]"
    BADGE = "[data-test=cart-quantity]"
    PROCEED = "[data-test=proceed-1]"
    LOGIN_EMAIL = "[data-test=email]"
    LOGIN_SUBMIT = "[data-test=login-submit]"
    # The remove control has no data-test attribute; it is the red button in each row.
    REMOVE_BUTTON = "tr a.btn-danger"
    EMPTY_MESSAGE = "The cart is empty. Nothing to display."

    @allure.step("Open cart")
    def open_cart(self) -> None:
        self.open("/checkout")

    def item_rows(self):
        return self.page.locator("tr", has=self.page.locator(self.TITLE))

    def empty_message(self):
        """The message shown when the cart has no items."""
        return self.page.get_by_text(self.EMPTY_MESSAGE, exact=True)

    @allure.step("Remove cart item at index {index}")
    def remove_item(self, index: int) -> None:
        self.page.locator(self.REMOVE_BUTTON).nth(index).click()

    def item_titles(self) -> list[str]:
        return [t.strip() for t in self.page.locator(self.TITLE).all_inner_texts()]

    def item_quantities(self) -> list[int]:
        values = self.page.locator(self.QUANTITY).evaluate_all(
            "els => els.map(e => e.tagName === 'INPUT' ? e.value : e.innerText)"
        )
        return [int(str(v).strip()) for v in values]

    def line_prices(self) -> list[float]:
        return [parse_money(t) for t in self.page.locator(self.LINE_PRICE).all_inner_texts()]

    def subtotal(self) -> float:
        text = self.page.locator("body").inner_text()
        match = re.search(r"Subtotal\s*\$\s*([0-9][0-9,]*(?:\.[0-9]+)?)", text)
        if not match:
            raise AssertionError("Subtotal not found on cart page")
        return float(match.group(1).replace(",", ""))

    def discount(self) -> float | None:
        """Return the discount amount as a positive number, or None if absent."""
        locator = self.page.locator(self.DISCOUNT)
        if locator.count() == 0:
            return None
        return abs(parse_money(locator.first.inner_text()))

    def total_locator(self):
        return self.page.locator(self.TOTAL).first

    def total(self) -> float:
        return parse_money(self.total_locator().inner_text())

    def has_rental_item(self) -> bool:
        return "Item for rent" in self.page.locator("body").inner_text()

    def badge(self):
        return self.page.locator(self.BADGE)

    def badge_count(self) -> int:
        return int(self.badge().inner_text()) if self.badge().count() else 0

    @allure.step("Proceed to checkout")
    def proceed_to_checkout(self) -> None:
        self.page.click(self.PROCEED)

    def sign_in_email_field(self):
        return self.page.locator(self.LOGIN_EMAIL)

    def sign_in_submit_button(self):
        return self.page.locator(self.LOGIN_SUBMIT)
