import os
from collections.abc import Iterator
from pathlib import Path

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page, sync_playwright

load_dotenv(Path(__file__).resolve().parent / ".env")


@pytest.fixture
def page() -> Iterator[Page]:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page()
        yield page
        browser.close()


@pytest.fixture
def base_url() -> str:
    value = os.getenv("BASE_URL")
    if not value:
        pytest.fail("BASE_URL is not set in the environment or .env file.")
    return value.rstrip("/")


@pytest.fixture
def sauce_credentials() -> tuple[str, str]:
    username = os.getenv("SAUCE_USERNAME")
    password = os.getenv("SAUCE_PASSWORD")
    if not username or not password:
        missing = [
            key
            for key, value in (
                ("SAUCE_USERNAME", username),
                ("SAUCE_PASSWORD", password),
            )
            if not value
        ]
        pytest.fail(f"Missing required environment variable(s): {', '.join(missing)}")
    return username, password