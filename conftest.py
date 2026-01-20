import os
import pytest
from playwright.sync_api import sync_playwright

def _env_int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, str(default)))
    except ValueError:
        return default

@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("BASE_URL", "https://www.automationexercise.com")

@pytest.fixture(scope="session")
def browser():
    headless = os.getenv("HEADLESS", "1") != "0"
    slow_mo = _env_int("SLOW_MO_MS", 0)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless, slow_mo=slow_mo)
        yield browser
        browser.close()

@pytest.fixture
def context(browser):
    ctx = browser.new_context()
    yield ctx
    ctx.close()

@pytest.fixture
def page(context):
    p = context.new_page()
    yield p
    p.close()
