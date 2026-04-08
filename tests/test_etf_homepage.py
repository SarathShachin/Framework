"""
tests/test_etf_homepage.py
──────────────────────────
Main test module for TCW ETF homepage validation.

Design principles:
  • Test logic lives here — pure orchestration, no locators or regex.
  • Page Objects (pages/) own all browser interaction.
  • Utils (utils/)   own logging, screenshots, reporting, email.
  • Config (config/) owns all values — no strings hard-coded here.

Validation rules per ETF fund page:
  ┌──────────────────────────┬──────────────┬───────────┐
  │ Check                    │ $ Value      │ As-of Date│
  ├──────────────────────────┼──────────────┼───────────┤
  │ Daily NAV (USD)          │ required     │ required  │
  │ Daily Return             │ required     │ required  │
  │ Total Net Assets (USD)   │ required     │ required  │
  │ Total Expense Ratio      │ required     │ —         │
  ├──────────────────────────┼──────────────┼───────────┤
  │ Fact Sheet  (document)   │ mandatory    │ —         │
  │ Prospectus  (document)   │ mandatory    │ —         │
  │ Commentary  (document)   │ optional     │ —         │
  └──────────────────────────┴──────────────┴───────────┘
"""

from playwright.sync_api import sync_playwright

from config  import config
from pages   import LandingPage, ETFListingPage, ETFFundPage
from utils   import get_logger, log_file, failure_screenshots, send_failure_email
from utils.reporter import reporter


logger = get_logger()


# ── Metric definitions ────────────────────────────────────────────────────────
# (label, dollar, require_date)
METRICS = [
    ("Daily NAV (USD)",        True,  True),
    ("Daily Return",           False, True),
    ("Total Net Assets (USD)", True,  True),
    ("Total Expense Ratio",    False, False),
]

# ── Document definitions ──────────────────────────────────────────────────────
# (label, mandatory)
DOCUMENTS = [
    ("Fact Sheet",  True),
    ("Prospectus",  True),
    ("Commentary",  False),
]


# ── Core validation logic ─────────────────────────────────────────────────────

def validate_etf(fund_page: ETFFundPage, symbol: str) -> None:
    """
    Runs all metric + document checks for one ETF.
    Each result is logged and recorded in the HTML reporter.
    Flow NEVER raises — all checks run regardless of individual failures.
    """
    logger.info(f"{'─'*50}")
    logger.info(f"Validating: {symbol}")
    logger.info(f"{'─'*50}")

    # Metric cards
    for label, dollar, require_date in METRICS:
        result = fund_page.check_metric(symbol, label, dollar=dollar, require_date=require_date)

        if result.status == "PASS":
            logger.info(f"[{symbol}] {label}: PASS — {result.detail}")
        elif result.status in ("FAIL",):
            logger.warning(f"[{symbol}] {label}: WARNING — {result.detail}")
            logger.error(  f"[{symbol}] {label}: FAIL — {result.detail}"
                          + (f" → Screenshot: {result.screenshot}" if result.screenshot else ""))

        reporter.record(
            symbol=symbol,
            check_name=label,
            status=result.status,
            detail=result.detail,
            screenshot=result.screenshot,
        )

    # Document links
    for label, mandatory in DOCUMENTS:
        result = fund_page.check_document(symbol, label, mandatory=mandatory)

        if result.status == "PASS":
            logger.info(f"[{symbol}] {label}: PASS — {result.detail}")
        elif result.status == "SKIP":
            logger.warning(f"[{symbol}] {label}: SKIP — {result.detail}")
        elif result.status == "FAIL":
            logger.warning(f"[{symbol}] {label}: WARNING — {result.detail}")
            logger.error(  f"[{symbol}] {label}: FAIL — {result.detail}"
                          + (f" → Screenshot: {result.screenshot}" if result.screenshot else ""))

        reporter.record(
            symbol=symbol,
            check_name=label,
            status=result.status,
            detail=result.detail,
            screenshot=result.screenshot,
        )


# ── Main test runner ──────────────────────────────────────────────────────────

def test_tcw_etf_homepage() -> None:
    logger.info("=" * 60)
    logger.info("TCW ETF Homepage Validation — START")
    logger.info("=" * 60)

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=config.browser.headless)
            context = browser.new_context()
            page    = context.new_page()

            # ── Page Objects ──────────────────────────────────────────
            landing      = LandingPage(page)
            listing_page = ETFListingPage(page)
            fund_page    = ETFFundPage(page)

            # ── Navigate to ETF listing ───────────────────────────────
            landing.open()
            landing.select_locale_and_investor()
            landing.navigate_to_etfs()
            logger.info("ETF listing page ready")

            # ── Discover all ETF symbols ──────────────────────────────
            symbols = listing_page.get_etf_symbols()

            # ── Validate each ETF ─────────────────────────────────────
            for symbol in symbols:
                try:
                    listing_page.search_and_open(symbol)
                    validate_etf(fund_page, symbol)
                    fund_page.go_back()
                    logger.info(f"[{symbol}] Navigated back\n")

                except Exception as e:
                    from utils.screenshot import save_failure
                    path = save_failure(page, symbol, "flow", "CRASH")
                    logger.error(f"[{symbol}] Unexpected crash → {e} → Screenshot: {path}")
                    reporter.record(symbol=symbol, check_name="Flow", status="FAIL",
                                    detail=str(e), screenshot=path)
                    try:
                        page.go_back()
                        listing_page.wait_for_load()
                    except Exception:
                        pass

            browser.close()

    except Exception as e:
        logger.error(f"Test suite crashed: {e}")

    # ── Post-run: save report, send email if failures ─────────────────
    report_path = reporter.save_html()

    logger.info("=" * 60)
    if failure_screenshots:
        logger.error(
            f"OVERALL RESULT: FAIL — "
            f"{len(failure_screenshots)} failure(s) | "
            f"Report: {report_path}"
        )
        send_failure_email(log_file, failure_screenshots)
    else:
        logger.info(f"OVERALL RESULT: PASS — All ETFs validated | Report: {report_path}")
    logger.info("=" * 60)


if __name__ == "__main__":
    test_tcw_etf_homepage()
