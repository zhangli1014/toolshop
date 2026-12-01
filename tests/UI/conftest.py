"""Fixtures for the UI suite.

The browser and page lifecycle is managed by pytest-playwright's ``browser``
and ``page`` fixtures. ``base_url`` comes from pytest.ini.
"""
import pytest
from playwright.sync_api import Page

from pages.cart_page import CartPage
from pages.home_page import HomePage


@pytest.fixture
def home_page(page: Page) -> HomePage:
    home = HomePage(page)
    home.open("/")
    return home


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)
