"""Sign-in page."""
import allure

from .base_page import BasePage


class LoginPage(BasePage):
    EMAIL = "[data-test=email]"
    PASSWORD = "[data-test=password]"
    SUBMIT = "[data-test=login-submit]"
    ERROR = "[data-test=login-error]"

    @allure.step("Open sign-in page")
    def open_sign_in(self) -> None:
        self.click_nav("nav-sign-in")
        self.page.wait_for_url("**/auth/login")

    @allure.step("Sign in as {email}")
    def login(self, email: str, password: str) -> None:
        self.log.info("Signing in as %s", email)
        self.page.fill(self.EMAIL, email)
        self.page.fill(self.PASSWORD, password)
        self.page.click(self.SUBMIT)
        self.page.wait_for_load_state("networkidle")

    def error_text(self) -> str:
        locator = self.page.locator(self.ERROR)
        return locator.first.inner_text().strip() if locator.count() else ""
