"""
config/config.py
────────────────
Central configuration for the TCW ETF automation framework.
All environment-specific values live here — no magic strings in test code.
"""

import os
from dataclasses import dataclass, field
from typing import List


@dataclass
class BrowserConfig:
    headless: bool = False
    timeout:  int  = 60000          # ms — default Playwright timeout
    slow_mo:  int  = 0              # ms between actions (useful for debugging)


@dataclass
class EmailConfig:
    sender:   str = "sandhiya.srinivasan@tcw.com"
    receiver: str = "sandhiya.srinivasan@tcw.com"
    smtp_host: str = "smtp.tcw.com"
    smtp_port: int = 25
    subject_prefix: str = "TCW ETF Automation"


@dataclass
class PathConfig:
    logs_dir:        str = "logs"
    reports_dir:     str = "reports"
    screenshots_dir: str = "reports/screenshots"


@dataclass
class SiteConfig:
    base_url:     str = "https://www.tcw.com"
    etf_path:     str = "/products/etfs"
    locale:       str = "United StatesEnglish"
    investor_type: str = "Institutional"   # or "Corporate"


@dataclass
class ETFConfig:
    """
    Fallback ETF list (used when dynamic scraping fails).
    Reflects the full ETF table visible on the TCW website.
    """
    fallback_symbols: List[str] = field(default_factory=lambda: [
        "FLXR", "PWRD", "VOTE", "ACLO", "SLNZ",
        "FIXT", "AIFD", "GRW",  "IGCB", "MUSE",
        "HYBX", "SUPP"
    ])

    # Words that look like tickers but are not
    ticker_exclude: List[str] = field(default_factory=lambda: [
        "YTD", "YR", "ETF", "CSV", "NAV", "USD", "PDF", "URL",
        "TCW", "US",  "ESG", "CLO", "AAA", "AUM", "MBS", "ABS",
        "PREV", "NEXT", "ALL", "NET", "SEC", "REG"
    ])


@dataclass
class AppConfig:
    browser:  BrowserConfig = field(default_factory=BrowserConfig)
    email:    EmailConfig   = field(default_factory=EmailConfig)
    paths:    PathConfig    = field(default_factory=PathConfig)
    site:     SiteConfig    = field(default_factory=SiteConfig)
    etf:      ETFConfig     = field(default_factory=ETFConfig)


# ── Singleton instance used across the framework ──────────────────────────────
config = AppConfig()
