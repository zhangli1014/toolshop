"""Product detail page, used for regular and rental products."""
import allure
from playwright.sync_api import Page, expect

from .base_page import DEFAULT_TIMEOUT_MS, BasePage
from .utils import parse_money

OUT_OF_STOCK_LABEL = "Out of stock"
ADDED_TO_CART = "Product added to shopping cart."
ADDED_TO_FAVORITES = "Product added to your favorites list."
UNAUTHORIZED_FAVORITE = "Unauthorized, can not add product to your favorite list."


class ProductDetailPage(BasePage):
    NAME = "[data-test=product-name]"
    UNIT_PRICE = "[data-test=unit-price]"
    QUANTITY = "[data-test=quantity]"
    ADD_TO_CART = "[data-test=add-to-cart]"
    ADD_TO_FAVORITES = "[data-test=add-to-favorites]"
    CATEGORY_BADGE = '[aria-label="category"]'
    RENTAL_SLIDER_POINTER = "span.ngx-slider-pointer-min"
    TOTAL_PRICE = "#total-price"

    @allure.step("Open product detail '{product_id}'")
    def goto_product(self, product_id: str) -> None:
        self.open(f"/product/{product_id}")

    def product_name(self) -> str:
        return self.page.locator(self.NAME).inner_text().strip()

    def unit_price(self) -> float:
        return parse_money(self.page.locator(self.UNIT_PRICE).inner_text())

    def category_badge(self):
        return self.page.locator(self.CATEGORY_BADGE).first

    @allure.step("Set quantity to {quantity}")
    def set_quantity(self, quantity: int) -> None:
        self.log.info("Setting quantity to %s", quantity)
        self.page.fill(self.QUANTITY, str(quantity))

    def quantity(self) -> int:
        return int(self.page.locator(self.QUANTITY).input_value())

    @allure.step("Add product to cart")
    def add_to_cart(self) -> None:
        self.log.info("Clicking Add to cart")
        self.page.click(self.ADD_TO_CART)
        self.expect_message(ADDED_TO_CART)

    @allure.step("Wait for out-of-stock product to render")
    def wait_for_out_of_stock(self) -> None:
        """Wait until the detail page shows the out-of-stock label and the add-to-cart button.

        The button is rendered after the product data loads, so reading its state
        right after ``networkidle`` can see an element that is not rendered yet.
        """
        expect(self.page.get_by_text(OUT_OF_STOCK_LABEL, exact=True).first).to_be_visible(
            timeout=DEFAULT_TIMEOUT_MS
        )
        expect(self.page.locator(self.ADD_TO_CART)).to_be_attached(timeout=DEFAULT_TIMEOUT_MS)

    def add_to_cart_enabled(self) -> bool:
        return self.page.locator(self.ADD_TO_CART).is_enabled()

    @allure.step("Click Add to favourites")
    def click_add_to_favorites(self) -> None:
        self.log.info("Clicking Add to favourites")
        self.page.click(self.ADD_TO_FAVORITES)

    @allure.step("Set rental duration to {hours} hour(s)")
    def set_rental_hours(self, hours: int) -> float:
        """Move the 1-10 hour slider and return the total shown on the page.

        The slider starts at 1 hour. Each ArrowRight press adds one hour.
        """
        if not 1 <= hours <= 10:
            raise ValueError("Rental duration must be between 1 and 10 hours")
        pointer = self.page.locator(self.RENTAL_SLIDER_POINTER)
        pointer.wait_for(state="visible")
        pointer.evaluate("el => el.focus()")
        for _ in range(hours - 1):
            self.page.keyboard.press("ArrowRight")
        self.log.info("Rental duration set to %s hour(s)", hours)
        return self.rental_total()

    def rental_hourly_rate(self) -> float:
        return parse_money(self.page.locator(self.UNIT_PRICE).inner_text())

    def rental_total(self) -> float:
        """Read the total price shown for the selected rental duration."""
        return parse_money(self.page.locator(self.TOTAL_PRICE).inner_text())
