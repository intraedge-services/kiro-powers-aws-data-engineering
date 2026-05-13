"""Unit tests for PySpark Glue job.

Tests transformation logic with mocked Spark context.
Executes in seconds without external dependencies.
"""

import pytest
from pyspark.sql import functions as F
from transformations import apply_transformations


class TestApplyTransformations:
    """Tests for the main transformation function."""

    def test_transforms_valid_data(self, sample_orders_df, mock_config, mock_logger):
        """Test that valid data is transformed correctly."""
        result = apply_transformations(sample_orders_df, mock_config, mock_logger)

        assert "processed_at" in result.columns
        assert "source_system" in result.columns
        assert result.count() == 3  # Deduplicated from 4 to 3

    def test_deduplicates_by_id(self, sample_orders_df, mock_config, mock_logger):
        """Test that duplicate records are removed by ID."""
        result = apply_transformations(sample_orders_df, mock_config, mock_logger)

        id_counts = result.groupBy("id").count().collect()
        for row in id_counts:
            assert row["count"] == 1, f"Duplicate found for id: {row['id']}"

    def test_handles_null_names(self, sample_orders_df, mock_config, mock_logger):
        """Test that null names are replaced with UNKNOWN."""
        result = apply_transformations(sample_orders_df, mock_config, mock_logger)

        null_names = result.filter(F.col("name").isNull()).count()
        assert null_names == 0

        unknown_names = result.filter(F.col("name") == "UNKNOWN").count()
        assert unknown_names == 1

    def test_casts_amount_to_double(self, sample_orders_df, mock_config, mock_logger):
        """Test that amount column is cast to double type."""
        result = apply_transformations(sample_orders_df, mock_config, mock_logger)

        amount_type = dict(result.dtypes)["amount"]
        assert amount_type == "double"

    def test_adds_metadata_columns(self, sample_orders_df, mock_config, mock_logger):
        """Test that metadata columns are added."""
        result = apply_transformations(sample_orders_df, mock_config, mock_logger)

        assert "processed_at" in result.columns
        assert "source_system" in result.columns

    def test_selects_only_needed_columns(self, spark, mock_config, mock_logger):
        """Test that extra columns are dropped (column projection)."""
        # Create DataFrame with extra columns
        data = [("id-1", "Alice", 10.0, "2024-01-01T00:00:00", "extra1", "extra2")]
        columns = ["id", "name", "amount", "created_at", "unused_col1", "unused_col2"]
        df = spark.createDataFrame(data, columns)

        result = apply_transformations(df, mock_config, mock_logger)

        assert "unused_col1" not in result.columns
        assert "unused_col2" not in result.columns
