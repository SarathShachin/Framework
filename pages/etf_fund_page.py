"""
pages/etf_fund_page.py
──────────────────────
Page Object for an individual ETF fund page.

Encapsulates all metric card and document link validations.
Returns structured CheckResult objects — no logging side-effects here,
so the test layer decides how to handle results.
"""

import re
from dataclasses import dataclass
from typing import Literal

from playwright.sync_api import Page

from pages.base_page import BasePage
from config import config
from utils.logger     import get_logger
from utils.screenshot import save_failure

logger = get_logger()

# Regex patterns
RE_DOLLAR  = re.compile(r"\$[\d,.]+[MBK]?")
RE_PERCENT = re.compile(r"[+\-]?[\d,.]+\s*%")
RE_NUMBER  = re.compile(r"[+\-]?[\d,.]+")
RE_DATE    = re.compile(r"as\s+of[:\s]+(\d{1,2}/\d{1,2}/\d{4})", re.I)
RE_DASH    = re.compile(r"^\s*[-–—]\s*$", re.M)

Status = Literal["PASS", "FAIL", "SKIP", "WARNING"]


@dataclass
class CheckResult:
    symbol:     str
    check_name: str
    status:     Status
    detail:     str  = ""
    screenshot: str  = ""


class ETFFundPage(BasePage):

    # ── Metric card validation ────────────────────────────────────────

    def check_metric(
        self,
        symbol:       str,
        label:        str,
        dollar:       bool = False,
        require_date: bool = True,
    ) -> CheckResult:
        """
        Validates a single metric card in the Fund information carousel.

        Card layout on page:
          ┌──────────────────────┐
          │  DAILY NAV (USD)     │  ← heading (searched by label)
          │  $40.33              │  ← value
          │  as of: 4/7/2026     │  ← date (required for cards 1-3 only)
          └──────────────────────┘

        Returns a CheckResult with status PASS / FAIL / WARNING.
        """
        try:
            carousel = self.page.get_by_label("Fund information carousel")
            heading  = carousel.get_by_text(re.compile(rf"^{re.escape(label)}$", re.I)).first
            card     = heading.locator("xpath=..").first
            text     = card.inner_text().strip()

            # Strip heading to get data body
            body = re.sub(re.escape(label), "", text, flags=re.I).strip()

            # No-data (page shows '-')
            if RE_DASH.search(body) or body in ("-", "–", "—", ""):
                path = save_failure(self.page, symbol, label, "NODATA")
                return CheckResult(
                    symbol=symbol, check_name=label, status="FAIL",
                    detail="Page shows '-' — no data published",
                    screenshot=path,
                )

            # Extract value
            if dollar:
                value_match = RE_DOLLAR.search(text)
            else:
                value_match = RE_PERCENT.search(text) or RE_NUMBER.search(text)

            # Extract date
            date_match = RE_DATE.search(text)

            has_value = bool(value_match)
            has_date  = bool(date_match) if require_date else True

            value_str = value_match.group(0).strip() if value_match else "N/A"
            date_str  = date_match.group(1).strip()  if date_match  else ("N/A" if require_date else "n/a")

            if has_value and has_date:
                detail = f"Value: {value_str}"
                if require_date:
                    detail += f" | As of: {date_str}"
                return CheckResult(symbol=symbol, check_name=label, status="PASS", detail=detail)

            # Build failure detail
            issues = []
            if not has_value:
                issues.append(f"{'Dollar ($)' if dollar else 'Value'} not found")
            if require_date and not has_date:
                issues.append("As of date (MM/DD/YYYY) not found")

            path = save_failure(self.page, symbol, label, "FAIL")
            return CheckResult(
                symbol=symbol, check_name=label, status="FAIL",
                detail=" | ".join(issues),
                screenshot=path,
            )

        except Exception as e:
            path = save_failure(self.page, symbol, label, "ERROR")
            return CheckResult(
                symbol=symbol, check_name=label, status="FAIL",
                detail=f"Card element not found → {e}",
                screenshot=path,
            )

    # ── Document link validation ──────────────────────────────────────

    def check_document(
        self,
        symbol:    str,
        label:     str,
        mandatory: bool = True,
    ) -> CheckResult:
        """
        Clicks a document link and verifies it opens a valid non-blank URL.

        mandatory=True  → FAIL if link absent or blank
        mandatory=False → SKIP (warning) if link absent
        """
        try:
            link = self.page.get_by_role(
                "link", name=re.compile(rf"^{re.escape(label)}$", re.I)
            ).first

            # Link not in DOM
            if link.count() == 0:
                if mandatory:
                    path = save_failure(self.page, symbol, label, "NO_DOC")
                    return CheckResult(
                        symbol=symbol, check_name=label, status="FAIL",
                        detail="No document found on page",
                        screenshot=path,
                    )
                else:
                    return CheckResult(
                        symbol=symbol, check_name=label, status="SKIP",
                        detail="Optional document not present",
                    )

            # Open popup
            with self.page.expect_popup(timeout=10000) as popup_info:
                link.click()

            popup = popup_info.value
            popup.wait_for_load_state("domcontentloaded")

            if popup.url not in ("", "about:blank"):
                popup.close()
                return CheckResult(
                    symbol=symbol, check_name=label, status="PASS",
                    detail=f"Opened: {popup.url}",
                )
            else:
                path = save_failure(self.page, symbol, label, "BLANK_DOC")
                popup.close()
                return CheckResult(
                    symbol=symbol, check_name=label, status="FAIL",
                    detail="Document URL is blank",
                    screenshot=path,
                )

        except Exception as e:
            if mandatory:
                path = save_failure(self.page, symbol, label, "DOC_ERROR")
                return CheckResult(
                    symbol=symbol, check_name=label, status="FAIL",
                    detail=f"Could not open document → {e}",
                    screenshot=path,
                )
            else:
                return CheckResult(
                    symbol=symbol, check_name=label, status="SKIP",
                    detail=f"Optional document error → {e}",
                )
