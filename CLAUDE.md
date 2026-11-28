# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Conventions

- **Testing framework:** pytest (Python).
- **Test location:** Store test files in the `tests/` directory. Use the naming conventions `test_*.py`.
- **Run all tests:** Use `pytest`.
- **Existing tests:** Do not modify assertions in existing tests unless the requirements have changed.

## Commands

There is no build step and no linter configured.

Setup (Python 3.14 used so far; Playwright browsers must be installed separately):
```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/playwright install chromium
```

Run:
```
pytest                                   # everything under tests/ (pytest.ini addopts apply)
pytest tests/E2E                         # E2E suite only
pytest -m e2e                            # by marker
pytest tests/E2E/test_shopping_flow.py::test_browse_add_to_cart   # single test
pytest tests/E2E/test_shopping_flow.py -k "search"                # by name substring
pytest --headed                          # show the browser (pytest-playwright option)
E2E_ALLOW_WRITE=1 pytest -m write        # tests that change data on the live site (still skipped by default)
E2E_CUSTOMER_EMAIL=... E2E_CUSTOMER_PASSWORD=... pytest -m requires_credentials
```

Each run writes three outputs under `reports/` (created at run time):
- `reports/report.html` — pytest-html, self-contained (from `--html`).
- `reports/allure-results/` — raw Allure JSON. View with `allure serve reports/allure-results`, which needs Java and the Allure CLI installed.
- `reports/logs/pytest.log` — DEBUG-level file log (from `log_file`).

## Architecture

**Target under test.** The E2E suite drives the public demo shop at `https://practicesoftwaretesting.com` (Angular SPA, `base_url` in `pytest.ini`). The backend API is at `https://api.practicesoftwaretesting.com`; no code exercises it yet (`tests/API` and `tests/UI` are empty).

**Requirements source.** `docs/product-{ui,e2e,api}-test-cases.md` define the case IDs (e.g. `E2E-SHOP-001`) used in test titles and `@allure.title`. Keep the ID in the title when adding a case from those docs.

**Layering (`tests/E2E/`).**
- `pages/` — Page Object Model. `BasePage` holds the shared `PRODUCT_CARD` selector, `open()`, and `expect_message()`. Each page class (`HomePage`, `ProductDetailPage`, `CartPage`, `LoginPage`, `RentalsPage`) owns its selectors and actions, and wraps actions in `@allure.step`.
- `conftest.py` — wires page objects into fixtures (`home`, `detail`, `cart`, `rentals`, `login`) that all receive pytest-playwright's built-in `page` fixture. Also defines:
  - an autouse fixture that captures each test's log records and attaches them to Allure;
  - a `pytest_runtest_makereport` hookwrapper that attaches a full-page screenshot on failure (it runs before `page` is torn down, so the screenshot captures the failing state);
  - `pytest_collection_modifyitems`, which skips `write`-marked tests unless `E2E_ALLOW_WRITE=1`;
  - the `customer_credentials` fixture, which skips the test when the env vars are missing.
- `config.py` — reads credentials and the write flag from environment variables. Credentials must never be committed.
- `utils.py` — `parse_money()` extracts the first number from text. The `$` sign is optional because the site sometimes renders it in a separate element.

**Isolation.** pytest-playwright creates a fresh browser context per test, so each test starts with an empty cart and no session. Tests within one run therefore do not share state, but they share the live catalog, so tests select products by position or search, not by fixed ID.

**Placeholders.** Many tests are skipped with `raise NotImplementedError` bodies (e.g. `E2E-DISC-002/003`, `E2E-LOC-*`, `E2E-FAV-002`, `E2E-ADM-*`). These are intentional gaps, not failures. Each skip reason says what is still unverified.

**Selectors.** The site exposes `data-test` attributes on most controls; prefer them. Exceptions in use: `#total-price` (id), and `span.ngx-slider-pointer-min` (rental duration slider, driven with `ArrowRight` key presses).

## Gotchas

- The public demo customer account gets locked after repeated failed sign-ins ("Account locked, too many failed attempts"). Do not retry sign-in in loops; check credentials before running `requires_credentials` tests.
- Tests that add to cart, favorite, or check out run against live data and may change it. Keep `write`-marked tests opt-in.
- `tests/E2E/__init__.py` makes `E2E` a package so relative imports (`from .pages...`) work. New test subpackages need the same.
- `reports/` is not in `.gitignore` yet.
- No unit tests exist for `tests/E2E/utils.py` or the page-object parsing helpers, even though the convention above requires them for new features.
