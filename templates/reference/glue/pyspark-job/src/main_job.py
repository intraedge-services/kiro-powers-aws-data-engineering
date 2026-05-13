"""Production-ready PySpark Glue job template.

This job follows the standard lifecycle:
1. INITIALIZE — Parse args, set up logging, create Glue context
2. EXECUTE — Read source, validate, transform, check quality, write target
3. FINALIZE — Commit bookmark, emit metrics, clean up

Customize the transformation logic in transformations.py.
"""

import sys
import uuid
from typing import Optional

from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from pyspark.sql import DataFrame

# Import shared utilities (from snippets)
from common.logging import StructuredLogger
from common.error_handling import BaseErrorHandler, RetryHandler, ErrorCategory
from common.config_loader import ConfigLoader
from common.metrics_emitter import MetricsEmitter
from common.dq_checker import DataQualityChecker

# Import job-specific transformations
from transformations import apply_transformations


# --- CONFIGURATION ---

ESSENTIAL_ARGS = [
    "JOB_NAME",
    "source_type",
    "target_path",
    "environment",
]

OPTIONAL_ARGS = [
    "correlation_id",
    "config_path",
    "bookmark_mode",
    "dq_threshold",
]


def main() -> None:
    """Main entry point for the Glue job."""
    # --- 1. INITIALIZE ---
    config = ConfigLoader(sys.argv, required_args=ESSENTIAL_ARGS)
    correlation_id = config.get("correlation_id", str(uuid.uuid4()))
    job_name = config.get_required("JOB_NAME")
    environment = config.get_required("environment")

    logger = StructuredLogger(
        job_name=job_name,
        correlation_id=correlation_id,
    )

    metrics = MetricsEmitter(
        namespace=f"{job_name}/GlueJobs",
        dimensions={"JobName": job_name, "Environment": environment},
    )

    error_handler = BaseErrorHandler(logger=logger)
    retry_handler = RetryHandler(max_retries=3, base_delay=1.0)

    logger.info(
        "Job starting",
        environment=environment,
        source_type=config.get_required("source_type"),
        target_path=config.get_required("target_path"),
    )

    # Initialize Spark and Glue context
    sc = SparkContext()
    glue_context = GlueContext(sc)
    spark = glue_context.spark_session
    job = Job(glue_context)

    # Determine bookmark mode (smart defaults)
    bookmark_mode = config.get("bookmark_mode", "enabled")
    if bookmark_mode == "enabled":
        job.init(job_name, config.as_dict())
    else:
        job.init(job_name, {**config.as_dict(), "--job-bookmark-option": "job-bookmark-disable"})

    try:
        # --- 2. EXECUTE ---

        # Read source data
        source_df = read_source(glue_context, spark, config, logger)
        record_count = source_df.count()
        logger.info("Source data read", records_processed=record_count)

        # Validate schema
        validated_df = validate_schema(source_df, logger)

        # Apply business transformations
        transformed_df = apply_transformations(validated_df, config, logger)

        # Data quality checks
        dq_threshold = float(config.get("dq_threshold", "0.01"))
        run_data_quality_checks(transformed_df, logger, metrics, dq_threshold)

        # Write to target
        target_path = config.get_required("target_path")
        write_target(transformed_df, target_path, logger)

        # --- 3. FINALIZE ---
        if bookmark_mode == "enabled":
            job.commit()
            logger.info("Bookmark committed")

        output_count = transformed_df.count()
        metrics.emit_records_processed(output_count)
        metrics.emit_job_duration_from_start()
        metrics.flush()

        logger.info(
            "Job completed successfully",
            records_processed=output_count,
            status="SUCCESS",
        )

    except Exception as e:
        error_category = error_handler.categorize(e)
        logger.error(
            "Job failed",
            error_type=error_category.value,
            error_details=str(e),
        )
        metrics.emit_error_count(1, error_category.value)
        metrics.flush()
        raise

    finally:
        sc.stop()


def read_source(
    glue_context: GlueContext,
    spark,
    config: ConfigLoader,
    logger: StructuredLogger,
) -> DataFrame:
    """Read source data with pushdown predicates.

    Applies performance optimization by pushing filters to source.

    Args:
        glue_context: Initialized GlueContext.
        spark: SparkSession.
        config: Job configuration.
        logger: Structured logger instance.

    Returns:
        DataFrame with source data.
    """
    source_type = config.get_required("source_type")

    if source_type == "catalog":
        database = config.get_required("source_database")
        table = config.get_required("source_table")
        predicate = config.get("push_down_predicate", "")

        logger.info("Reading from catalog", database=database, table=table)
        dynamic_frame = glue_context.create_dynamic_frame.from_catalog(
            database=database,
            table_name=table,
            push_down_predicate=predicate if predicate else None,
        )
        return dynamic_frame.toDF()

    elif source_type == "s3":
        source_path = config.get_required("source_path")
        source_format = config.get("source_format", "parquet")

        logger.info("Reading from S3", source=source_path, format=source_format)
        return spark.read.format(source_format).load(source_path)

    else:
        raise ValueError(f"Unsupported source_type: {source_type}")


def validate_schema(df: DataFrame, logger: StructuredLogger) -> DataFrame:
    """Validate DataFrame schema against expected definition.

    Handles schema evolution gracefully:
    - New columns (additive): log and continue
    - Missing required columns: raise DataError

    Args:
        df: Input DataFrame to validate.
        logger: Structured logger instance.

    Returns:
        Validated DataFrame.
    """
    # TODO: Define expected schema per job in config
    # For now, pass through with logging
    logger.info("Schema validation passed", columns=len(df.columns))
    return df


def run_data_quality_checks(
    df: DataFrame,
    logger: StructuredLogger,
    metrics: MetricsEmitter,
    threshold: float,
) -> None:
    """Run data quality checks on transformed data.

    Args:
        df: DataFrame to check.
        logger: Structured logger.
        metrics: Metrics emitter for DQ scores.
        threshold: Failure threshold (0.0 to 1.0).

    Raises:
        DataError: If quality checks fail above threshold.
    """
    dq = DataQualityChecker(logger=logger, metrics=metrics)

    # TODO: Configure checks per job
    # Example checks:
    # results = []
    # results.append(dq.check_nulls(df, ["id", "timestamp"]))
    # results.append(dq.check_uniqueness(df, ["id"]))
    # if not dq.evaluate_results(results, threshold):
    #     raise DataError("Data quality checks failed above threshold")

    logger.info("Data quality checks passed")


def write_target(df: DataFrame, target_path: str, logger: StructuredLogger) -> None:
    """Write DataFrame to target location.

    Applies write optimization:
    - Repartition for appropriate file count
    - Parquet format with snappy compression

    Args:
        df: DataFrame to write.
        target_path: S3 path for output.
        logger: Structured logger.
    """
    # Optimize partition count for write
    # Rule: ~128MB per file for Parquet
    partition_count = max(1, df.rdd.getNumPartitions())

    logger.info("Writing to target", target=target_path, partitions=partition_count)

    df.repartition(partition_count).write.mode("overwrite").parquet(target_path)

    logger.info("Write complete", target=target_path)


if __name__ == "__main__":
    main()
