"""
conftest.py
───────────
pytest configuration file.
Defines shared fixtures available to all tests.
"""

import pytest
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page

from config import config
from utils.logger     import get_logger
from utils.screenshot import clear as clear_screenshots
from utils.reporter   import reporter

logger = get_logger()


@pytest.fixture(scope="session")
def browser_instance():
    """Session-scoped browser — launched once for the entire test run."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=config.browser.headless)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser_instance: Browser):
    """Function-scoped page — fresh context per test."""
    context = browser_instance.new_context()
    page    = context.new_page()
    page.set_default_timeout(config.browser.timeout)
    yield page
    context.close()


@pytest.fixture(scope="session", autouse=True)
def reset_state():
    """Clears shared state before the session starts."""
    clear_screenshots()
    yield
