"""Business transformation logic.

Customize this module with your specific transformation logic.
The main_job.py calls apply_transformations() with the validated DataFrame.

Guidelines:
- Keep transformations pure (input DataFrame → output DataFrame)
- Use Spark built-in functions over Python UDFs
- Select only needed columns early
- Document business rules in docstrings
"""

from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from common.logging import StructuredLogger
from common.config_loader import ConfigLoader


def apply_transformations(
    df: DataFrame,
    config: ConfigLoader,
    logger: StructuredLogger,
) -> DataFrame:
    """Apply business transformations to source data.

    This is the main customization point. Implement your
    specific ETL logic here.

    Args:
        df: Validated source DataFrame.
        config: Job configuration for transformation parameters.
        logger: Structured logger for progress tracking.

    Returns:
        Transformed DataFrame ready for target write.
    """
    logger.info("Applying transformations", input_columns=len(df.columns))

    # Example transformation pipeline:
    result = (
        df
        # Select only needed columns (performance: column projection early)
        .select("id", "name", "amount", "created_at")
        # Type casting
        .withColumn("amount", F.col("amount").cast("double"))
        # Null handling
        .withColumn("name", F.coalesce(F.col("name"), F.lit("UNKNOWN")))
        # Timestamp normalization
        .withColumn("created_at", F.to_timestamp("created_at"))
        # Deduplication by key
        .dropDuplicates(["id"])
        # Add metadata columns
        .withColumn("processed_at", F.current_timestamp())
        .withColumn("source_system", F.lit(config.get("source_system", "unknown")))
    )

    logger.info("Transformations complete", output_columns=len(result.columns))
    return result
