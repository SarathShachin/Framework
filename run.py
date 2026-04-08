"""
run.py
──────
Single entry point to run the full TCW ETF automation suite.

Usage:
    python run.py                  # default: headed browser
    python run.py --headless       # CI / no display
    python run.py --symbol AIFD    # run for one ETF only (debugging)
    python run.py --headless --symbol GRW
"""

import argparse
import sys
import os

# Ensure project root is on the path so all imports resolve
sys.path.insert(0, os.path.dirname(__file__))

from config import config
from utils.logger import get_logger

logger = get_logger()


def parse_args():
    parser = argparse.ArgumentParser(description="TCW ETF Automation Framework")
    parser.add_argument(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode (no UI). Useful for CI pipelines.",
    )
    parser.add_argument(
        "--symbol",
        type=str,
        default=None,
        help="Run validation for a single ETF symbol only (e.g. --symbol AIFD).",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    # Apply CLI overrides to config
    config.browser.headless = args.headless

    if args.symbol:
        # Override fallback list to a single symbol for targeted debugging
        config.etf.fallback_symbols = [args.symbol.upper()]
        logger.info(f"Single-symbol mode: {args.symbol.upper()}")

    logger.info(f"Headless: {config.browser.headless}")

    # Import and run the test
    from tests.test_etf_homepage import test_tcw_etf_homepage
    test_tcw_etf_homepage()


if __name__ == "__main__":
    main()
