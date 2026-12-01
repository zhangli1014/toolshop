"""Home page: search, sidebar filters, sorting, and the product grid."""
import re

import allure
from playwright.sync_api import Page, Response

from .base_page import DEFAULT_TIMEOUT_MS, PRODUCT_CARD, BasePage
from .product_detail_page import ProductDetailPage
from .utils import parse_money

PRODUCT_ID = re.compile(r"^product-(.+)$")


class HomePage(BasePage):
    SEARCH_INPUT = "[data-test=search-query]"
    SEARCH_BUTTON = "[data-test=search-submit]"
    SORT = "[data-test=sort]"
    CATEGORY_CHECKBOX = "[data-test^='category-']"
    BRAND_CHECKBOX = "[data-test^='brand-']"
    OUT_OF_STOCK_BADGE = "[data-test=out-of-stock]"

    @allure.step("Search for '{keyword}'")
    def search(self, keyword: str) -> None:
        """Submit a search and wait until the grid shows its results.

        The grid is polled until its product names differ from the snapshot
        taken before the search. If the results are identical to the grid shown
        before the search, the poll times out and raises an AssertionError.
        """
        self.log.info("Searching for %r", keyword)
        before = self.product_names()
        self.page.fill(self.SEARCH_INPUT, keyword)
        self.page.click(self.SEARCH_BUTTON)
        # expect.poll is not available in the Python sync API, so poll in the browser instead.
        self.page.wait_for_function(
            """([selector, before]) => {
                const now = [...document.querySelectorAll(selector)].map(e => e.innerText.trim());
                return JSON.stringify(now) !== JSON.stringify(before);
            }""",
            arg=[f"{PRODUCT_CARD} [data-test=product-name]", before],
            timeout=DEFAULT_TIMEOUT_MS,
        )
        self.log.info("Search results shown: %s", self.product_names())

    @allure.step("Select category '{name}'")
    def select_category(self, name: str | None = None) -> None:
        """Tick a sidebar category.

        With ``name``, click the label whose text matches exactly.
        Without it, tick the first category checkbox.
        """
        before = self.product_cards().count()
        self.log.info("Product cards before selecting category %r: %s", name, before)

        if name is None:
            self._tick_checkbox(self.CATEGORY_CHECKBOX)
        else:
            self.log.info("Selecting category %r", name)
            label = self.page.locator("label").filter(
                has_text=re.compile(rf"^\s*{re.escape(name)}\s*$")
            ).first
            self._apply_filter(label.click)

        after = self.product_cards().count()
        self.log.info("Product cards after selecting category %r: %s", name, after)

    def select_first_category(self) -> None:
        """Tick the first category checkbox. Same as ``select_category()``."""
        self.select_category()

    @allure.step("Tick first brand checkbox")
    def select_first_brand(self) -> None:
        self._tick_checkbox(self.BRAND_CHECKBOX)

    @allure.step("Sort by '{value}'")
    def sort_by(self, value: str) -> None:
        """Change the sort order and wait for the product list to be re-fetched.

        Waiting for the list request avoids reading the grid before the new
        order has been applied.
        """
        self.log.info("Sorting by %r", value)
        self._apply_filter(lambda: self.page.select_option(self.SORT, value=value))

    def product_names(self) -> list[str]:
        locator = self.page.locator(f"{PRODUCT_CARD} [data-test=product-name]")
        return [t.strip() for t in locator.all_inner_texts()]

    def product_prices(self) -> list[float]:
        locator = self.page.locator(f"{PRODUCT_CARD} [data-test=product-price]")
        return [parse_money(t) for t in locator.all_inner_texts()]

    def product_ids(self) -> list[str]:
        attrs = self.product_cards().evaluate_all("els => els.map(e => e.getAttribute('data-test'))")
        ids = []
        for attr in attrs:
            match = PRODUCT_ID.match(attr or "")
            if not match:
                raise ValueError(f"Unexpected product card data-test attribute: {attr!r}")
            ids.append(match.group(1))
        return ids

    def out_of_stock_cards(self):
        return self.product_cards().filter(has=self.page.locator(self.OUT_OF_STOCK_BADGE))

    @allure.step("Open first product in the grid")
    def open_first_product(self) -> None:
        self._open_product_at(0)

    def detail_page(self) -> ProductDetailPage:
        return ProductDetailPage(self.page)

    @allure.step("Add product at index {index} to cart from home page")
    def add_product_to_cart(self, index: int) -> float:
        """Open the product at ``index``, add it to the cart, and return its unit price.

        This always starts from the home page (``/``), even if the caller is on another page.
        """
        self.open("/")
        self._open_product_at(index)
        detail = self.detail_page()
        unit_price = detail.unit_price()
        detail.add_to_cart()
        return unit_price

    def _open_product_at(self, index: int) -> None:
        card = self.product_cards().nth(index)
        card.wait_for(state="visible")
        self.log.info("Opening product card at index %s", index)
        card.click()
        self.page.wait_for_load_state("networkidle")

    def _tick_checkbox(self, checkbox_selector: str) -> None:
        """Tick the first checkbox matching ``checkbox_selector``.

        The input may be visually hidden, so the click goes to its
        associated <label> when there is one, otherwise to the input itself.
        """
        self.log.info("Ticking checkbox matching %s", checkbox_selector)
        checkbox = self.page.locator(checkbox_selector).first
        checkbox.wait_for(state="attached")
        self._apply_filter(lambda: checkbox.evaluate(
            """el => {
                const label = el.closest('label') ||
                    (el.id && document.querySelector(`label[for="${el.id}"]`));
                (label || el).click();
            }"""
        ))

    def _apply_filter(self, action) -> None:
        """Run ``action`` and wait until the product list has been re-fetched.

        The grid is refreshed by a product-list request that uses GET or QUERY
        (the site uses QUERY for filter and sort). ``networkidle`` alone can
        return before that request is sent, so the response is awaited explicitly.
        """
        with self.page.expect_response(self._is_product_list_request, timeout=DEFAULT_TIMEOUT_MS) as info:
            action()
        info.value.finished()
        self.page.wait_for_load_state("networkidle")

    @staticmethod
    def _is_product_list_request(response: Response) -> bool:
        return response.request.method in ("GET", "QUERY") and "/products" in response.url
