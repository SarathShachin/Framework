"""
utils/reporter.py
─────────────────
Generates a self-contained HTML report after the test run summarising
every ETF's PASS / FAIL / SKIP results in a clean table.
"""

import os
from datetime import datetime
from dataclasses import dataclass, field
from typing import Literal

from config import config
from utils.logger import get_logger

logger = get_logger()

Status = Literal["PASS", "FAIL", "SKIP", "WARNING"]


@dataclass
class CheckResult:
    symbol:     str
    check_name: str
    status:     Status
    detail:     str = ""
    screenshot: str = ""


class Reporter:
    def __init__(self):
        self.results:    list[CheckResult] = []
        self.start_time: datetime          = datetime.now()

    def record(
        self,
        symbol:     str,
        check_name: str,
        status:     Status,
        detail:     str = "",
        screenshot: str = "",
    ) -> None:
        self.results.append(CheckResult(symbol, check_name, status, detail, screenshot))

    def save_html(self) -> str:
        """Renders and saves the HTML report. Returns the file path."""
        os.makedirs(config.paths.reports_dir, exist_ok=True)
        timestamp   = self.start_time.strftime("%Y%m%d_%H%M%S")
        report_path = os.path.join(config.paths.reports_dir, f"tcw_report_{timestamp}.html")

        total  = len(self.results)
        passed = sum(1 for r in self.results if r.status == "PASS")
        failed = sum(1 for r in self.results if r.status == "FAIL")
        skipped = sum(1 for r in self.results if r.status in ("SKIP", "WARNING"))
        overall = "PASS" if failed == 0 else "FAIL"
        overall_color = "#2ecc71" if overall == "PASS" else "#e74c3c"

        rows = ""
        for r in self.results:
            color = {
                "PASS":    "#2ecc71",
                "FAIL":    "#e74c3c",
                "SKIP":    "#95a5a6",
                "WARNING": "#f39c12",
            }.get(r.status, "#bdc3c7")

            screenshot_link = ""
            if r.screenshot and os.path.exists(r.screenshot):
                rel = os.path.relpath(r.screenshot, config.paths.reports_dir)
                screenshot_link = f'<a href="{rel}" target="_blank">📷 View</a>'

            rows += f"""
            <tr>
                <td><code>{r.symbol}</code></td>
                <td>{r.check_name}</td>
                <td style="color:{color}; font-weight:bold;">{r.status}</td>
                <td>{r.detail}</td>
                <td>{screenshot_link}</td>
            </tr>"""

        duration = (datetime.now() - self.start_time).seconds
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>TCW ETF Automation Report — {timestamp}</title>
<style>
  body {{ font-family: 'Segoe UI', Arial, sans-serif; background:#f4f6f9; margin:0; padding:20px; }}
  h1   {{ color:#2c3e50; }}
  .summary {{ display:flex; gap:20px; margin-bottom:24px; flex-wrap:wrap; }}
  .card {{ background:#fff; border-radius:8px; padding:16px 24px; box-shadow:0 2px 6px rgba(0,0,0,.08); min-width:120px; text-align:center; }}
  .card h2 {{ margin:0 0 4px; font-size:2rem; }}
  .card p  {{ margin:0; color:#7f8c8d; font-size:.85rem; }}
  .overall {{ font-size:1.4rem; font-weight:bold; color:{overall_color}; }}
  table  {{ width:100%; border-collapse:collapse; background:#fff; border-radius:8px; overflow:hidden; box-shadow:0 2px 6px rgba(0,0,0,.08); }}
  th     {{ background:#2c3e50; color:#fff; padding:12px 16px; text-align:left; }}
  td     {{ padding:10px 16px; border-bottom:1px solid #ecf0f1; }}
  tr:last-child td {{ border-bottom:none; }}
  tr:hover td {{ background:#f9f9f9; }}
  code   {{ background:#eef; padding:2px 6px; border-radius:3px; font-size:.9em; }}
  a      {{ color:#3498db; text-decoration:none; }}
</style>
</head>
<body>
<h1>TCW ETF Automation Report</h1>
<p style="color:#7f8c8d;">Run: {self.start_time.strftime('%Y-%m-%d %H:%M:%S')} &nbsp;|&nbsp; Duration: {duration}s</p>

<div class="summary">
  <div class="card"><h2>{total}</h2><p>Total Checks</p></div>
  <div class="card"><h2 style="color:#2ecc71;">{passed}</h2><p>Passed</p></div>
  <div class="card"><h2 style="color:#e74c3c;">{failed}</h2><p>Failed</p></div>
  <div class="card"><h2 style="color:#95a5a6;">{skipped}</h2><p>Skipped</p></div>
  <div class="card"><span class="overall">{overall}</span><p>Overall</p></div>
</div>

<table>
  <thead>
    <tr>
      <th>Symbol</th>
      <th>Check</th>
      <th>Status</th>
      <th>Detail</th>
      <th>Screenshot</th>
    </tr>
  </thead>
  <tbody>
    {rows}
  </tbody>
</table>
</body>
</html>"""

        with open(report_path, "w", encoding="utf-8") as f:
            f.write(html)

        logger.info(f"HTML report saved → {report_path}")
        return report_path


# ── Singleton reporter used across the framework ──────────────────────────────
reporter = Reporter()
