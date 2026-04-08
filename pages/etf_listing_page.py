"""
pages/etf_listing_page.py
─────────────────────────
Page Object for the TCW ETF listing page (tcw.com/products/etfs).
Responsible for discovering all ETF ticker symbols dynamically.
"""

import re
from collections import Counter

from pages.base_page import BasePage
from config import config
from utils.logger import get_logger

logger = get_logger()


class ETFListingPage(BasePage):

    def get_etf_symbols(self) -> list[str]:
        """
        Attempts three progressively broader strategies to discover all
        ETF tickers from the listing page, then falls back to config.

        Returns a deduplicated ordered list of ticker symbols.
        """
        exclude = set(config.etf.ticker_exclude)

        def is_ticker(s: str) -> bool:
            return bool(re.match(r"^[A-Z]{2,5}$", s)) and s not in exclude

        # Strategy 1 — Badge / pill elements (most precise)
        symbols = self._strategy_badges(is_ticker)
        if symbols:
            logger.info(f"[Scrape S1] Found {len(symbols)} ETFs: {', '.join(symbols)}")
            return symbols

        # Strategy 2 — Fund row links
        symbols = self._strategy_links(is_ticker)
        if symbols:
            logger.info(f"[Scrape S2] Found {len(symbols)} ETFs: {', '.join(symbols)}")
            return symbols

        # Strategy 3 — Full page text frequency
        symbols = self._strategy_text_scan(is_ticker)
        if symbols:
            logger.info(f"[Scrape S3] Found {len(symbols)} ETFs: {', '.join(symbols)}")
            return symbols

        # Fallback
        logger.warning("All scrape strategies failed — using fallback list from config")
        return list(config.etf.fallback_symbols)

    # ── Private strategies ────────────────────────────────────────────

    def _strategy_badges(self, is_ticker) -> list[str]:
        try:
            self.page.wait_for_selector(
                "a[href*='/products/etfs/'], [class*='ticker'], [class*='badge']",
                timeout=15000
            )
            symbols = []
            for el in self.page.locator("span, div, p").all():
                try:
                    txt = el.inner_text().strip()
                    if is_ticker(txt):
                        symbols.append(txt)
                except Exception:
                    pass
            return list(dict.fromkeys(symbols))
        except Exception as e:
            logger.debug(f"Strategy 1 (badges) failed: {e}")
            return []

    def _strategy_links(self, is_ticker) -> list[str]:
        try:
            symbols = []
            for link in self.page.locator("a[href*='/products/etfs/']").all():
                for part in re.findall(r"\b([A-Z]{2,5})\b", link.inner_text().strip()):
                    if is_ticker(part):
                        symbols.append(part)
            return list(dict.fromkeys(symbols))
        except Exception as e:
            logger.debug(f"Strategy 2 (links) failed: {e}")
            return []

    def _strategy_text_scan(self, is_ticker) -> list[str]:
        try:
            full_text  = self.page.inner_text("body")
            candidates = re.findall(r"\b([A-Z]{2,5})\b", full_text)
            counts     = Counter(c for c in candidates if is_ticker(c))
            return [sym for sym, cnt in counts.most_common() if cnt >= 2]
        except Exception as e:
            logger.debug(f"Strategy 3 (text scan) failed: {e}")
            return []

    # ── Navigation ────────────────────────────────────────────────────

    def search_and_open(self, symbol: str) -> None:
        """Searches for a ticker and clicks through to its fund page."""
        # Dismiss any modal that may have re-appeared after navigating back
        self.dismiss_overlay()

        self.fill_search("Search", symbol)
        self.press_enter_on("Search")
        logger.info(f"[{symbol}] Search completed")

        # Dismiss again — overlay can appear between search and click
        self.dismiss_overlay()

        link = self.page.get_by_role("link", name=re.compile(symbol, re.I)).first
        link.wait_for(state="visible")
        link.click()
        self.wait_for_load()
        logger.info(f"[{symbol}] Fund page opened")
