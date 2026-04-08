"""
utils/mailer.py
───────────────
Sends a failure notification email with the log file and all failure
screenshots attached.
"""

import os
import smtplib
from email.message import EmailMessage

from config import config
from utils.logger import get_logger

logger = get_logger()


def send_failure_email(log_file: str, screenshot_paths: list[str] | None = None) -> None:
    """
    Sends a failure notification email.

    Args:
        log_file         : Path to the run's .log file
        screenshot_paths : List of failure screenshot paths to attach
    """
    screenshot_paths = screenshot_paths or []
    cfg = config.email

    msg = EmailMessage()
    msg["Subject"] = (
        f"{cfg.subject_prefix} — FAILED "
        f"({len(screenshot_paths)} failure screenshot(s))"
    )
    msg["From"] = cfg.sender
    msg["To"]   = cfg.receiver

    # ── Email body ────────────────────────────────────────────────────
    lines = [
        "TCW ETF automation run completed with FAILURES.",
        "",
        f"Log file    : {log_file}",
        f"Screenshots : {len(screenshot_paths)} failure(s)",
        "",
    ]
    if screenshot_paths:
        lines.append("Failed checks:")
        for p in screenshot_paths:
            lines.append(f"  • {os.path.basename(p)}")
    lines += ["", "Please review the attached files for full details."]
    msg.set_content("\n".join(lines))

    # ── Attach log ────────────────────────────────────────────────────
    _attach_file(msg, log_file, "text", "plain")

    # ── Attach screenshots ────────────────────────────────────────────
    for path in screenshot_paths:
        _attach_file(msg, path, "image", "png")

    # ── Send ──────────────────────────────────────────────────────────
    try:
        with smtplib.SMTP(cfg.smtp_host, cfg.smtp_port) as smtp:
            smtp.send_message(msg)
        logger.info(f"Failure email sent to {cfg.receiver}")
    except Exception as e:
        logger.error(f"Failed to send email → {e}")


def _attach_file(msg: EmailMessage, path: str, maintype: str, subtype: str) -> None:
    if not os.path.exists(path):
        logger.warning(f"Attachment not found, skipping: {path}")
        return
    with open(path, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype=maintype,
            subtype=subtype,
            filename=os.path.basename(path)
        )
