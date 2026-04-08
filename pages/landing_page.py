"""
pages/landing_page.py
─────────────────────
Page Object for the TCW.com landing page.
Handles locale selection and investor-type toggle.
"""

from pages.base_page import BasePage
from config import config
from utils.logger import get_logger

logger = get_logger()


class LandingPage(BasePage):

    def open(self) -> None:
        logger.info("Opening TCW website")
        self.goto(config.site.base_url)

    def select_locale_and_investor(self) -> None:
        """
        Clicks through the locale / investor-type gate:
          US → Continue → Institutional
        """
        logger.info("Selecting locale: US / Institutional")
        self.page.get_by_role("button", name="US").click()
        self.page.locator(f"[id=\"{config.site.locale}\"]").nth(1)
        self.page.get_by_role("button", name="Continue").nth(1).click()

        # Toggle to Institutional (away from Corporate default)
        self.page.get_by_role("button", name="Corporate").click()
        self.page.get_by_role("button", name=config.site.investor_type).click()

    def navigate_to_etfs(self) -> None:
        logger.info("Navigating to ETF listing page")
        self.page.hover("text=Investments")
        self.page.click("text=ETFs")
        self.wait_for_load()
