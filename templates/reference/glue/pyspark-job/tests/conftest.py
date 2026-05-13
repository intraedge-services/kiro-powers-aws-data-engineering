"""pytest fixtures for Glue job unit tests.

Provides mocked SparkSession and sample data for testing
without requiring a real Spark cluster.
"""

import pytest
from unittest.mock import MagicMock, patch
from pyspark.sql import SparkSession


@pytest.fixture(scope="session")
def spark():
    """Create a local SparkSession for testing.

    Uses local mode with minimal configuration for fast test execution.
    Session is shared across all tests in the session.
    """
    return (
        SparkSession.builder
        .master("local[1]")
        .appName("test")
        .config("spark.sql.shuffle.partitions", "1")
        .config("spark.default.parallelism", "1")
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )


@pytest.fixture
def sample_orders_df(spark):
    """Sample orders DataFrame for testing transformations."""
    data = [
        ("order-001", "Alice", 99.99, "2024-01-15T10:30:00"),
        ("order-002", "Bob", 149.50, "2024-01-15T11:00:00"),
        ("order-003", None, 25.00, "2024-01-15T12:00:00"),
        ("order-001", "Alice", 99.99, "2024-01-15T10:30:00"),  # Duplicate
    ]
    columns = ["id", "name", "amount", "created_at"]
    return spark.createDataFrame(data, columns)


@pytest.fixture
def mock_logger():
    """Mocked StructuredLogger for testing."""
    logger = MagicMock()
    logger.info = MagicMock()
    logger.warning = MagicMock()
    logger.error = MagicMock()
    return logger


@pytest.fixture
def mock_config():
    """Mocked ConfigLoader for testing."""
    config = MagicMock()
    config.get.return_value = "unknown"
    config.get_required.return_value = "test-value"
    return config


@pytest.fixture
def mock_metrics():
    """Mocked MetricsEmitter for testing."""
    metrics = MagicMock()
    metrics.emit_records_processed = MagicMock()
    metrics.emit_error_count = MagicMock()
    metrics.flush = MagicMock()
    return metrics
