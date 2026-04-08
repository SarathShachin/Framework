"""
utils/screenshot.py
───────────────────
Handles all screenshot saving.  Every failure screenshot is registered
in a shared list so the email reporter can attach them all at the end.
"""

import os
from datetime import datetime
from playwright.sync_api import Page

from config import config
from utils.logger import get_logger

logger = get_logger()

# Accumulated list of failure screenshot paths (appended by save_failure)
failure_screenshots: list[str] = []


def save_failure(page: Page, symbol: str, label: str, suffix: str = "FAIL") -> str:
    """
    Captures a screenshot, saves it under reports/screenshots/, registers
    the path in failure_screenshots, and returns the path.

    Args:
        page    : Playwright Page object
        symbol  : ETF ticker (e.g. "AIFD")
        label   : Check label (e.g. "Daily NAV (USD)")
        suffix  : File suffix to identify failure type
                  (FAIL | NODATA | NO_DOC | BLANK_DOC | ERROR | CRASH)

    Returns:
        Absolute path to the saved screenshot file.
    """
    os.makedirs(config.paths.screenshots_dir, exist_ok=True)

    safe_label = label.replace(" ", "_").replace("/", "_").replace("(", "").replace(")", "")
    timestamp  = datetime.now().strftime("%H%M%S")
    filename   = f"{symbol}_{safe_label}_{suffix}_{timestamp}.png"
    path       = os.path.join(config.paths.screenshots_dir, filename)

    try:
        page.screenshot(path=path, full_page=False)
        failure_screenshots.append(path)
        logger.debug(f"Screenshot saved → {path}")
    except Exception as e:
        logger.error(f"Could not save screenshot for [{symbol}] {label} → {e}")

    return path


def clear():
    """Resets the failure list (useful between test runs)."""
    failure_screenshots.clear()
