# TCW ETF Automation Framework

Industry-standard Playwright automation framework for validating TCW ETF fund pages.

---

## Project Structure

```
tcw_framework/
│
├── config/
│   └── config.py          # All configuration (URLs, timeouts, email, ETF list)
│
├── pages/                 # Page Object Model
│   ├── base_page.py       # Shared browser helpers (click, wait, navigate)
│   ├── landing_page.py    # TCW homepage — locale selection + navigation
│   ├── etf_listing_page.py# ETF table — dynamic ticker discovery
│   └── etf_fund_page.py   # Individual fund page — metric + document checks
│
├── tests/
│   └── test_etf_homepage.py  # Test orchestration (clean, no locators)
│
├── utils/
│   ├── logger.py          # UTF-8 file + console logger
│   ├── screenshot.py      # Failure screenshot manager
│   ├── reporter.py        # HTML report generator
│   └── mailer.py          # Failure email with log + screenshots attached
│
├── logs/                  # Auto-created — timestamped .log files
├── reports/               # Auto-created — HTML reports
│   └── screenshots/       # Auto-created — failure screenshots
│
├── conftest.py            # pytest fixtures (browser, page)
├── requirements.txt
└── README.md
```

---

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Install Playwright browsers
playwright install chromium

# 3. Run the tests
python tests/test_etf_homepage.py

# Or run with pytest
pytest tests/ -v
```

---

## What Gets Validated

For every ETF in the listing table:

| Check                  | Rule                                  |
|------------------------|---------------------------------------|
| Daily NAV (USD)        | $ value present + as-of date MM/DD/YYYY |
| Daily Return           | % value present + as-of date MM/DD/YYYY |
| Total Net Assets (USD) | $ value present + as-of date MM/DD/YYYY |
| Total Expense Ratio    | Value present (no date expected)      |
| Fact Sheet             | Link opens a valid document — **mandatory** |
| Prospectus             | Link opens a valid document — **mandatory** |
| Commentary             | Link opens a valid document — optional (SKIP if missing) |

---

## Outputs

| Output | Location |
|--------|----------|
| Run log | `logs/tcw_test_YYYYMMDD_HHMMSS.log` |
| HTML report | `reports/tcw_report_YYYYMMDD_HHMMSS.html` |
| Failure screenshots | `reports/screenshots/` |
| Failure email | Sent automatically if any check fails |

---

## Configuration

Edit `config/config.py` to change:
- `BrowserConfig.headless` → `True` for CI/headless runs
- `EmailConfig` → sender, receiver, SMTP host
- `ETFConfig.fallback_symbols` → update if new ETFs are added
- `BrowserConfig.timeout` → increase for slow networks
