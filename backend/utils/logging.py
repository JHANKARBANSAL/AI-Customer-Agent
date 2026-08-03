"""Centralized logging configuration.

This module exists so the application can configure logging in one place and
keep log format consistent across routers, services, and repositories.
"""

import logging
from typing import Optional


class RequestIdFilter(logging.Filter):
    """Attach a request_id field to log records when available."""

    def filter(self, record: logging.LogRecord) -> bool:
        if not hasattr(record, "request_id"):
            record.request_id = None
        return True


def configure_logging(log_level: Optional[str] = None) -> None:
    """Configure application-level logging."""
    level_name = (log_level or "INFO").upper()
    level = getattr(logging, level_name, logging.INFO)

    handler = logging.StreamHandler()
    handler.setFormatter(
        logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s | request_id=%(request_id)s"
        )
    )

    root_logger = logging.getLogger()
    root_logger.setLevel(level)
    root_logger.handlers.clear()
    root_logger.addHandler(handler)
    root_logger.addFilter(RequestIdFilter())
