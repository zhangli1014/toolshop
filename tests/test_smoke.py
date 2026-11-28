from playwright.sync_api import sync_playwright

def test_wrong_title():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://practicesoftwaretesting.com")
        assert "Practice Software Testing - Toolshop" in page.title()
        browser.close()