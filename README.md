# SauceDemo end-to-end test

This project uses pytest, Playwright, and the Page Object Model to log in to
SauceDemo, add two products to the cart, and complete checkout.

## Setup

Install the Python dependencies and Chromium:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Set `BASE_URL`, `SAUCE_USERNAME`, and `SAUCE_PASSWORD` in `.env`.

## Run

```bash
pytest
```

Page objects are in `pages/`; the end-to-end test is in `tests/`.
