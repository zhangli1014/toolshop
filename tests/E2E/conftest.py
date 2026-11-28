"""Shared fixtures and hooks for the E2E suite.

- Page objects are created per test from the pytest-playwright ``page`` fixture.
  pytest-playwright creates a fresh browser context per test, so each test
  starts with an empty cart and no session.
- Each test's log output is captured and attached to the Allure report.
- A screenshot is attached to the Allure report when a test fails.
- Tests marked ``write`` run only when E2E_ALLOW_WRITE=1.
- Tests marked ``requires_credentials`` are skipped when the matching
  E2E_* environment variables are not set.
"""
import io
import logging

import allure
import pytest

from . import config
from .pages.cart_page import CartPage
from .pages.home_page import HomePage
from .pages.login_page import LoginPage
from .pages.product_detail_page import ProductDetailPage
from .pages.rentals_page import RentalsPage

LOG_FORMAT = "%(asctime)s %(levelname)-8s %(name)s: %(message)s"


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    for item in items:
        if "tests/E2E" not in str(item.fspath).replace("\\", "/"):
            continue
        if item.get_closest_marker("write") and not config_allow_write():
            item.add_marker(
                pytest.mark.skip(reason="Writes data on the target site; set E2E_ALLOW_WRITE=1 to run")
            )


def config_allow_write() -> bool:
    return config.ALLOW_WRITE


@pytest.fixture(autouse=True)
def _capture_test_log(request):
    """Capture log records emitted during a test and attach them to Allure."""
    stream = io.StringIO()
    handler = logging.StreamHandler(stream)
    handler.setLevel(logging.DEBUG)
    handler.setFormatter(logging.Formatter(LOG_FORMAT))
    root = logging.getLogger()
    root.addHandler(handler)
    try:
        yield
    finally:
        root.removeHandler(handler)
        allure.attach(
            stream.getvalue() or "(no log output)",
            name="test log",
            attachment_type=allure.attachment_type.TEXT,
        )


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page is not None:
            try:
                png = page.screenshot(full_page=True)
                allure.attach(png, name="failure screenshot", attachment_type=allure.attachment_type.PNG)
                logging.getLogger("conftest").error("Failure screenshot attached for %s", item.name)
            except Exception as exc:  # the browser may already be closed
                logging.getLogger("conftest").warning("Could not capture screenshot: %s", exc)


@pytest.fixture
def home(page) -> HomePage:
    return HomePage(page)


@pytest.fixture
def detail(page) -> ProductDetailPage:
    return ProductDetailPage(page)


@pytest.fixture
def cart(page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def rentals(page) -> RentalsPage:
    return RentalsPage(page)


@pytest.fixture
def login(page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def customer_credentials() -> tuple[str, str]:
    if not (config.CUSTOMER_EMAIL and config.CUSTOMER_PASSWORD):
        pytest.skip("Set E2E_CUSTOMER_EMAIL and E2E_CUSTOMER_PASSWORD to run this test")
    return config.CUSTOMER_EMAIL, config.CUSTOMER_PASSWORD
