# 8tickers Playwright Tests

UI test automation for [8tickers.com](https://8tickers.com), a stock screener web app.

## Stack

- Python 3.10+
- Playwright
- Pytest
- Page Object Model
- pytest-html reports
- GitHub Actions CI

## Project structure

```
pages/        Page Objects
tests/        Test cases
conftest.py   Shared fixtures
pytest.ini    Pytest settings
```

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest
```

Run with a visible browser:

```bash
pytest --headed --slowmo 500
```

Run only smoke tests:

```bash
pytest -m smoke
```

The HTML report is saved to `reports/report.html`.

## CI

Tests run on every push to `main`, on pull requests, and every Monday.
The HTML report is available in the workflow run artifacts.
