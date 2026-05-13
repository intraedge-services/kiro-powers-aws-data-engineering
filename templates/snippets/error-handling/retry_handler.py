"""Retry handler with exponential backoff.

Retries operations that fail with transient errors.
Uses exponential backoff with jitter to avoid thundering herd.
"""

import random
import time
from typing import Any, Callable, TypeVar

from common.logging import StructuredLogger
from common.error_handling.base_error_handler import (
    BaseErrorHandler,
    ErrorCategory,
    TransientError,
)

T = TypeVar("T")


class RetryHandler:
    """Retry operations with exponential backoff for transient errors.

    Args:
        max_retries: Maximum number of retry attempts (default: 3).
        base_delay: Base delay in seconds (default: 1.0).
        max_delay: Maximum delay cap in seconds (default: 60.0).
        logger: Optional structured logger.
    """

    def __init__(
        self,
        max_retries: int = 3,
        base_delay: float = 1.0,
        max_delay: float = 60.0,
        logger: StructuredLogger = None,
    ) -> None:
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.max_delay = max_delay
        self.logger = logger
        self._error_handler = BaseErrorHandler(logger) if logger else None

    def execute_with_retry(self, operation: Callable[..., T], *args: Any, **kwargs: Any) -> T:
        """Execute an operation with retry logic for transient errors.

        Args:
            operation: Callable to execute.
            *args: Positional arguments for the operation.
            **kwargs: Keyword arguments for the operation.

        Returns:
            Result of the operation.

        Raises:
            Exception: The last exception if all retries are exhausted.
        """
        last_exception = None

        for attempt in range(self.max_retries + 1):
            try:
                return operation(*args, **kwargs)
            except Exception as e:
                last_exception = e
                category = self._categorize(e)

                # Only retry transient errors
                if category != ErrorCategory.TRANSIENT:
                    raise

                if attempt >= self.max_retries:
                    if self.logger:
                        self.logger.error(
                            "Max retries exhausted",
                            attempt=attempt + 1,
                            max_retries=self.max_retries,
                            error_details=str(e),
                        )
                    raise

                # Calculate delay with exponential backoff + jitter
                delay = min(
                    self.base_delay * (2 ** attempt) + random.uniform(0, 1),
                    self.max_delay,
                )

                if self.logger:
                    self.logger.warning(
                        "Transient error, retrying",
                        attempt=attempt + 1,
                        max_retries=self.max_retries,
                        delay_seconds=round(delay, 2),
                        error_details=str(e),
                    )

                time.sleep(delay)

        # Should not reach here, but satisfy type checker
        raise last_exception  # type: ignore

    def _categorize(self, error: Exception) -> ErrorCategory:
        """Categorize error using BaseErrorHandler if available."""
        if self._error_handler:
            return self._error_handler.categorize(error)
        # Default: check if it's explicitly a TransientError
        if isinstance(error, TransientError):
            return ErrorCategory.TRANSIENT
        return ErrorCategory.INFRASTRUCTURE
