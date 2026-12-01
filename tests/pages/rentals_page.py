"""Rental product listing page."""
import allure

from .base_page import BasePage


class RentalsPage(BasePage):
    @allure.step("Open rentals page")
    def open(self, path: str = "/rentals") -> None:
        super().open(path)

    def first_product_card(self):
        return self.product_cards().first

    @allure.step("Open first rental product")
    def open_first_product(self) -> None:
        self.log.info("Opening first rental product")
        self.product_cards().first.click()
        self.page.wait_for_load_state("networkidle")
