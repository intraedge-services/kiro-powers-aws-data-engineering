"""Structured JSON logger for AWS Glue jobs.

Provides consistent, CloudWatch-friendly logging with mandatory fields
and automatic sensitive data redaction.
"""

import json
import logging
import re
import sys
import uuid
from datetime import datetime, timezone
from typing import Any, Optional


# Patterns to redact from log output (SECURITY-03)
SENSITIVE_PATTERNS = re.compile(
    r"(password|secret|token|api_key|apikey|ssn|credit_card|authorization)",
    re.IGNORECASE,
)


class StructuredLogger:
    """JSON structured logger with mandatory fields.

    All log entries include: timestamp, correlation_id, job_name, level, message.
    Additional context fields can be passed as kwargs.

    Args:
        job_name: Name of the Glue job.
        correlation_id: Unique ID for tracing (auto-generated if not provided).
        level: Minimum log level (default: INFO).
    """

    def __init__(
        self,
        job_name: str,
        correlation_id: Optional[str] = None,
        level: str = "INFO",
    ) -> None:
        self.job_name = job_name
        self.correlation_id = correlation_id or str(uuid.uuid4())
        self._level = getattr(logging, level.upper(), logging.INFO)
        self._extra_context: dict[str, Any] = {}

        # Configure Python logging to suppress default format
        logging.basicConfig(level=self._level, format="%(message)s", stream=sys.stdout)
        self._logger = logging.getLogger(job_name)
        self._logger.setLevel(self._level)

    def with_context(self, **extra_fields: Any) -> "StructuredLogger":
        """Create a new logger with additional persistent context fields.

        Args:
            **extra_fields: Additional fields to include in every log entry.

        Returns:
            New StructuredLogger instance with extra context.
        """
        new_logger = StructuredLogger(
            job_name=self.job_name,
            correlation_id=self.correlation_id,
            level=logging.getLevelName(self._level),
        )
        new_logger._extra_context = {**self._extra_context, **extra_fields}
        return new_logger

    def info(self, message: str, **kwargs: Any) -> None:
        """Log an INFO level message."""
        self._log("INFO", message, **kwargs)

    def warning(self, message: str, **kwargs: Any) -> None:
        """Log a WARNING level message."""
        self._log("WARNING", message, **kwargs)

    def error(self, message: str, **kwargs: Any) -> None:
        """Log an ERROR level message."""
        self._log("ERROR", message, **kwargs)

    def critical(self, message: str, **kwargs: Any) -> None:
        """Log a CRITICAL level message."""
        self._log("CRITICAL", message, **kwargs)

    def _log(self, level: str, message: str, **kwargs: Any) -> None:
        """Emit a structured JSON log entry.

        Args:
            level: Log level string.
            message: Human-readable log message.
            **kwargs: Additional context fields.
        """
        entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "correlation_id": self.correlation_id,
            "job_name": self.job_name,
            "level": level,
            "message": message,
            **self._extra_context,
            **self._redact_sensitive(kwargs),
        }

        log_line = json.dumps(entry, default=str)

        log_level = getattr(logging, level, logging.INFO)
        if log_level >= self._level:
            self._logger.log(log_level, log_line)

    def _redact_sensitive(self, data: dict[str, Any]) -> dict[str, Any]:
        """Redact sensitive values from log data.

        Args:
            data: Dictionary of log context fields.

        Returns:
            Dictionary with sensitive values replaced by [REDACTED].
        """
        redacted = {}
        for key, value in data.items():
            if SENSITIVE_PATTERNS.search(key):
                redacted[key] = "[REDACTED]"
            elif isinstance(value, str) and SENSITIVE_PATTERNS.search(value):
                redacted[key] = "[REDACTED]"
            else:
                redacted[key] = value
        return redacted
