"""
pages/base_page.py
──────────────────
Base class for all Page Objects.
Wraps the Playwright Page with common helpers (wait, safe_click, etc.)
so individual page objects stay clean and readable.
"""

from playwright.sync_api import Page
from config import config
from utils.logger import get_logger

logger = get_logger()


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.page.set_default_timeout(config.browser.timeout)

    # ── Navigation ────────────────────────────────────────────────────
    def goto(self, url: str) -> None:
        logger.debug(f"Navigating to: {url}")
        self.page.goto(url)
        self.wait_for_load()

    def go_back(self) -> None:
        self.page.go_back()
        self.wait_for_load()
        self.dismiss_overlay()

    # ── Waits ─────────────────────────────────────────────────────────
    def wait_for_load(self) -> None:
        self.page.wait_for_load_state("networkidle")

    def wait_for_selector(self, selector: str, timeout: int = 15000) -> None:
        self.page.wait_for_selector(selector, timeout=timeout)

    # ── Actions ───────────────────────────────────────────────────────
    def dismiss_overlay(self) -> None:
        """
        Detects and dismisses any blocking modal / overlay dialog before
        performing an action.

        Covers:
          • Investor-type gate  (role=dialog + Continue button)
          • Cookie / consent banners
          • Any full-screen blocking div[role="dialog"]

        Safe to call even when no overlay is present — silently no-ops.
        """
        try:
            # Full-screen blocking dialog (class="z-5 fixed left-0 top-0 h-screen w-screen")
            dialog = self.page.locator(
                "div[role='dialog'].fixed, div[role='dialog'][class*='h-screen']"
            ).first
            if dialog.is_visible(timeout=2000):
                logger.debug("Overlay detected — attempting to dismiss")

                # Try: Continue button (investor gate re-appearing)
                continue_btn = self.page.get_by_role("button", name="Continue")
                if continue_btn.count() > 0 and continue_btn.first.is_visible(timeout=1000):
                    continue_btn.first.click()
                    self.wait_for_load()
                    logger.debug("Dismissed overlay via Continue button")
                    return

                # Try: Accept / Close / OK / Agree buttons (cookie banners etc.)
                for label in ("Accept", "Accept All", "Close", "OK", "Agree", "Got it"):
                    btn = self.page.get_by_role("button", name=label)
                    if btn.count() > 0 and btn.first.is_visible(timeout=500):
                        btn.first.click()
                        self.wait_for_load()
                        logger.debug(f"Dismissed overlay via '{label}' button")
                        return

                # Try: press Escape as last resort
                self.page.keyboard.press("Escape")
                logger.debug("Dismissed overlay via Escape key")

        except Exception:
            pass  # No overlay present — carry on

    def safe_click(self, locator) -> None:
        self.dismiss_overlay()
        locator.wait_for(state="visible")
        locator.click()

    def fill_search(self, name: str, value: str) -> None:
        self.dismiss_overlay()
        box = self.page.get_by_role("textbox", name=name)
        box.fill(value)
        self.wait_for_load()

    def press_enter_on(self, name: str) -> None:
        self.page.get_by_role("textbox", name=name).press("Enter")
        self.wait_for_load()
