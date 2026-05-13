"""Base error handling with categorized exceptions.

Categorizes errors into: TransientError, DataError, InfrastructureError, ConfigurationError.
Each category has different handling behavior.
"""

from enum import Enum
from typing import Optional

from common.logging import StructuredLogger


class ErrorCategory(Enum):
    """Error categories with different handling strategies."""

    TRANSIENT = "transient"          # Retry with backoff
    DATA = "data"                    # Log + threshold check
    INFRASTRUCTURE = "infrastructure"  # Fail immediately
    CONFIGURATION = "configuration"  # Fail immediately (no retry)


class DataError(Exception):
    """Error in data quality, schema, or content."""
    pass


class InfrastructureError(Exception):
    """Error in infrastructure (permissions, resources, connectivity)."""
    pass


class ConfigurationError(Exception):
    """Error in job configuration (missing args, invalid config)."""
    pass


class TransientError(Exception):
    """Transient error that may succeed on retry."""
    pass


class BaseErrorHandler:
    """Categorizes and handles errors based on type.

    Args:
        logger: Structured logger for error reporting.
    """

    # Known transient error patterns
    TRANSIENT_PATTERNS = [
        "throttl",
        "timeout",
        "timed out",
        "connection reset",
        "503",
        "429",
        "too many requests",
        "service unavailable",
        "temporary",
    ]

    INFRASTRUCTURE_PATTERNS = [
        "access denied",
        "permission",
        "not found",
        "does not exist",
        "forbidden",
        "unauthorized",
    ]

    CONFIGURATION_PATTERNS = [
        "missing argument",
        "invalid argument",
        "required parameter",
        "configuration error",
        "invalid config",
    ]

    def __init__(self, logger: StructuredLogger) -> None:
        self.logger = logger

    def categorize(self, error: Exception) -> ErrorCategory:
        """Categorize an exception into an error category.

        Args:
            error: The exception to categorize.

        Returns:
            ErrorCategory indicating how to handle this error.
        """
        # Check explicit exception types first
        if isinstance(error, DataError):
            return ErrorCategory.DATA
        if isinstance(error, InfrastructureError):
            return ErrorCategory.INFRASTRUCTURE
        if isinstance(error, ConfigurationError):
            return ErrorCategory.CONFIGURATION
        if isinstance(error, TransientError):
            return ErrorCategory.TRANSIENT

        # Pattern matching on error message
        error_msg = str(error).lower()

        for pattern in self.TRANSIENT_PATTERNS:
            if pattern in error_msg:
                return ErrorCategory.TRANSIENT

        for pattern in self.INFRASTRUCTURE_PATTERNS:
            if pattern in error_msg:
                return ErrorCategory.INFRASTRUCTURE

        for pattern in self.CONFIGURATION_PATTERNS:
            if pattern in error_msg:
                return ErrorCategory.CONFIGURATION

        # Default: treat unknown errors as infrastructure (fail safe)
        return ErrorCategory.INFRASTRUCTURE

    def handle(self, error: Exception, context: Optional[dict] = None) -> None:
        """Log and handle an error based on its category.

        Args:
            error: The exception to handle.
            context: Additional context for logging.
        """
        category = self.categorize(error)
        self.logger.error(
            f"Error occurred: {category.value}",
            error_type=category.value,
            error_details=str(error),
            **(context or {}),
        )
