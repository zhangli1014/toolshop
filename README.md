# Toolshop Practice Tests

Automated UI tests for the public demo shop at <https://practicesoftwaretesting.com>, written with pytest and Playwright. The suite uses the Page Object Model, reports with pytest-html and Allure, and writes run logs to a file.

The backend API is at `https://api.practicesoftwaretesting.com`. No test code calls it yet.

## Requirements

- Python 3.14 (the suite has been run with this version)
- A Chromium browser installed through Playwright (see setup below)
- Java and the Allure command-line tool, only if you want to open the Allure HTML report

## Setup

Run these commands from the project root:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/playwright install chromium
```

Activate the environment with `source .venv/bin/activate` if you prefer, then run the commands without the `.venv/bin/` prefix.

## Running the tests

Run everything from the project root, so that the report paths in `pytest.ini` resolve correctly:

```bash
pytest                                  # all tests under tests/
pytest tests/UI                         # UI smoke tests
pytest tests/E2E                        # E2E flow tests
pytest tests/test_smoke.py              # single file
pytest tests/E2E/test_shopping_flow.py::test_browse_add_to_cart   # single test
pytest -k "search"                      # tests whose names match a keyword
pytest -m smoke                         # tests marked as smoke
pytest --headed                         # show the browser window
```

### Markers

| Marker | Meaning |
|---|---|
| `e2e` | End-to-end flow test |
| `smoke` | Core test that should run on every change |
| `write` | Changes data on the live site. Skipped unless `E2E_ALLOW_WRITE=1` |
| `requires_credentials` | Needs a customer or admin account. Skipped unless the matching variables are set |

### Environment variables

| Variable | Purpose |
|---|---|
| `E2E_CUSTOMER_EMAIL`, `E2E_CUSTOMER_PASSWORD` | Customer account for sign-in tests |
| `E2E_ADMIN_EMAIL`, `E2E_ADMIN_PASSWORD` | Admin account for back-office tests |
| `E2E_ALLOW_WRITE=1` | Allow tests that create or change data on the live site |

Credentials are never stored in the repository. Set them in the shell before running:

```bash
export E2E_CUSTOMER_EMAIL=...
export E2E_CUSTOMER_PASSWORD=...
pytest -m requires_credentials
```

The demo customer account is locked after repeated failed sign-ins. Check the credentials before running these tests more than once.

## Outputs

Each run writes to `reports/` (ignored by git):

- `reports/report.html`: self-contained HTML report from pytest-html.
- `reports/allure-results/`: raw Allure results. To view them as a web report, install the Allure command-line tool and Java, then run `allure serve reports/allure-results`.
- `reports/logs/pytest.log`: DEBUG-level log of the whole run.

Each test's log output and a screenshot on failure are attached to the Allure report.

## Project layout

```
tests/
  pages/        Page objects shared by all UI suites (base, home, product detail, cart, login, rentals)
  E2E/          End-to-end flow tests, with fixtures in conftest.py and config in config.py
  UI/           UI smoke tests for search, filters, sorting, cart, and checkout
  API/          Placeholder, no tests yet
  test_smoke.py Single browser check
docs/           Test design documents (UI, E2E, API cases)
notes/          Working notes and reusable prompts
pytest.ini      Options, markers, logging, and report paths
requirements.txt
```

`pytest.ini` sets `pythonpath = tests`, so every suite imports the shared page objects with `from pages...`.

## Known gaps

- Many E2E cases are placeholders. They are skipped with `raise NotImplementedError` because their selectors or behaviour have not been verified. See the skip reasons in each test file.
- `tests/UI/` contains suites that have not all been run after the most recent refactoring. Run them before relying on the results.
- `tests/API/` is empty.
- No lint configuration or CI pipeline is set up.
