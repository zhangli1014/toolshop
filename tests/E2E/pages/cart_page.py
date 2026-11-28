"""Cart review page (served at /checkout)."""
import re

import allure

from ..utils import parse_money
from .base_page import BasePage


class CartPage(BasePage):
    TITLE = "[data-test=product-title]"
    QUANTITY = "[data-test=product-quantity]"
    LINE_PRICE = "[data-test=line-price]"
    TOTAL = "[data-test=cart-total]"
    SUB_TOTAL = "[data-test=cart-subtotal]"
    DISCOUNT = "[data-test=cart-discount]"

    @allure.step("Open cart")
    def open_cart(self) -> None:
        self.open("/checkout")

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
        text = self.page.locator(self.SUB_TOTAL).inner_text()
        match = re.search(r"\$\s*([0-9][0-9,]*(?:\.[0-9]+)?)", text)
        if not match:
            raise AssertionError("Subtotal not found on cart page")
        return float(match.group(1).replace(",", ""))

    def discount(self) -> float | None:
        """Return the discount amount as a positive number, or None if absent."""
        locator = self.page.locator(self.DISCOUNT)
        if locator.count() == 0:
            return None
        return abs(parse_money(locator.first.inner_text()))

    def total(self) -> float:
        return parse_money(self.page.locator(self.TOTAL).first.inner_text())

    def has_rental_item(self) -> bool:
        return "Item for rent" in self.page.locator("body").inner_text()
