"""Home page: product grid, search, and sidebar filters."""
import allure

from .base_page import BasePage


class HomePage(BasePage):
    SEARCH_INPUT = "[data-test=search-query]" #css selector [attribute=value]
    SEARCH_BUTTON = "[data-test=search-submit]"
    CATEGORY_CHECKBOX = "[data-test^='category-']"
    BRAND_CHECKBOX = "[data-test^='brand-']"
    OUT_OF_STOCK_BADGE = "[data-test=out-of-stock]"

    @allure.step("Search for '{keyword}'")
    def search(self, keyword: str) -> None:
        self.log.info("Searching for %r", keyword)
        self.page.fill(self.SEARCH_INPUT, keyword)
        self.page.click(self.SEARCH_BUTTON)
        self.page.wait_for_load_state("networkidle")

    def product_names(self) -> list[str]:
        return [
            name.strip()
            for name in self.page.locator(
                "[data-test^='product-']:not([data-test='product-name']) "
                "[data-test=product-name]"
            ).all_inner_texts()
        ]

    @allure.step("Open first product in the grid")
    def open_first_product(self) -> None:
        card = self.product_cards().first
        card.wait_for(state="visible")
        self.log.info("Opening first product card")
        card.click()
        self.page.wait_for_load_state("networkidle")

    @allure.step("Tick first category checkbox")
    def select_first_category(self) -> None:
        self.log.info("Selecting first category")
        self.page.locator(self.CATEGORY_CHECKBOX).first.click()
        self.page.wait_for_load_state("networkidle")

    @allure.step("Tick first brand checkbox")
    def select_first_brand(self) -> None:
        self.log.info("Selecting first brand")
        self.page.locator(self.BRAND_CHECKBOX).first.click()
        self.page.wait_for_load_state("networkidle")

    def out_of_stock_cards(self):
        return self.product_cards().filter(
            has=self.page.locator(self.OUT_OF_STOCK_BADGE)
        )
