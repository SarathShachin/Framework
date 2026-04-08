"""
utils/logger.py
───────────────
Configures a logger that writes to both:
  • A timestamped log file  (logs/tcw_test_YYYYMMDD_HHMMSS.log)
  • The console (stdout)    — colour-coded by level

Usage:
    from utils.logger import get_logger, log_file
    logger = get_logger()
"""

import logging
import os
import sys
from datetime import datetime

from config import config


def _setup_logger() -> tuple[logging.Logger, str]:
    os.makedirs(config.paths.logs_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_path  = os.path.join(config.paths.logs_dir, f"tcw_test_{timestamp}.log")

    fmt = "%(asctime)s | %(levelname)-8s | %(message)s"

    logger = logging.getLogger("tcw_etf")
    logger.setLevel(logging.DEBUG)
    logger.handlers.clear()

    # ── File handler (UTF-8) ──────────────────────────────────────────
    fh = logging.FileHandler(log_path, encoding="utf-8")
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(logging.Formatter(fmt))
    logger.addHandler(fh)

    # ── Console handler ───────────────────────────────────────────────
    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(logging.INFO)
    ch.setFormatter(logging.Formatter(fmt))
    logger.addHandler(ch)

    return logger, log_path


logger, log_file = _setup_logger()


def get_logger() -> logging.Logger:
    return logger
