"""Base page object shared by the E2E and UI suites."""
import logging

import allure
from playwright.sync_api import Page, expect

# Product cards on list pages carry data-test="product-<ULID>".
# Exclude the child elements that also start with "product-".
PRODUCT_CARD = (
    "[data-test^='product-']"
    ":not([data-test='product-name'])"
    ":not([data-test='product-price'])"
    ":not([data-test='product-description'])"
)

DEFAULT_TIMEOUT_MS = 10_000


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.log = logging.getLogger(self.__class__.__name__)

    @allure.step("Open '{path}'")
    def open(self, path: str = "/") -> None:
        self.log.info("Navigating to %s", path)
        self.page.goto(path)
        self.page.wait_for_load_state("networkidle")

    @allure.step("Click navigation item '{test_id}'")
    def click_nav(self, test_id: str) -> None:
        self.log.info("Clicking nav item %s", test_id)
        self.page.locator(f"[data-test={test_id}]").click()
        self.page.wait_for_load_state("networkidle")

    @allure.step("Expect message containing '{text}'")
    def expect_message(self, text: str) -> None:
        self.log.info("Expecting message: %s", text)
        expect(self.page.get_by_text(text, exact=False).first).to_be_visible(
            timeout=DEFAULT_TIMEOUT_MS
        )

    def product_cards(self):
        return self.page.locator(PRODUCT_CARD)
