"""Production-ready Python Shell Glue job template.

For lightweight operations that don't require Spark:
- API calls and data fetching
- Small file processing
- Notifications and alerts
- Data catalog operations
"""

import sys
import uuid
import json
from typing import Any, Optional

import boto3
from awsglue.utils import getResolvedOptions

from common.logging import StructuredLogger
from common.error_handling import BaseErrorHandler, RetryHandler, ErrorCategory
from common.config_loader import ConfigLoader
from common.metrics_emitter import MetricsEmitter


# --- CONFIGURATION ---

ESSENTIAL_ARGS = [
    "JOB_NAME",
    "environment",
    "operation",
]


def main() -> None:
    """Main entry point for the Python Shell job."""
    # --- 1. INITIALIZE ---
    config = ConfigLoader(sys.argv, required_args=ESSENTIAL_ARGS)
    correlation_id = config.get("correlation_id", str(uuid.uuid4()))
    job_name = config.get_required("JOB_NAME")
    environment = config.get_required("environment")
    operation = config.get_required("operation")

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

    # Initialize boto3 session
    region = config.get("region", "us-east-1")
    session = boto3.Session(region_name=region)

    logger.info(
        "Job starting",
        environment=environment,
        operation=operation,
        region=region,
    )

    try:
        # --- 2. EXECUTE ---

        # Load secrets if needed (NEVER hardcode credentials)
        secrets = load_secrets(session, config, logger)

        # Execute the operation with retry for transient errors
        result = retry_handler.execute_with_retry(
            execute_operation,
            session=session,
            operation=operation,
            config=config,
            secrets=secrets,
            logger=logger,
        )

        # --- 3. FINALIZE ---
        metrics.emit_records_processed(result.get("records_processed", 1))
        metrics.emit_job_duration_from_start()
        metrics.flush()

        logger.info(
            "Job completed successfully",
            operation=operation,
            result_summary=result.get("summary", "OK"),
            status="SUCCESS",
        )

    except Exception as e:
        error_category = error_handler.categorize(e)
        logger.error(
            "Job failed",
            error_type=error_category.value,
            error_details=str(e),
            operation=operation,
        )
        metrics.emit_error_count(1, error_category.value)
        metrics.flush()
        raise


def load_secrets(
    session: boto3.Session,
    config: ConfigLoader,
    logger: StructuredLogger,
) -> dict:
    """Load secrets from AWS Secrets Manager.

    Args:
        session: boto3 session.
        config: Job configuration.
        logger: Structured logger.

    Returns:
        Dictionary of secret key-value pairs.
    """
    secret_name = config.get("secret_name")
    if not secret_name:
        return {}

    logger.info("Loading secrets", secret_name=secret_name)
    client = session.client("secretsmanager")

    response = client.get_secret_value(SecretId=secret_name)
    return json.loads(response["SecretString"])


def execute_operation(
    session: boto3.Session,
    operation: str,
    config: ConfigLoader,
    secrets: dict,
    logger: StructuredLogger,
) -> dict:
    """Execute the job's main operation.

    Customize this function with your specific logic.

    Args:
        session: boto3 session.
        operation: Operation type from job arguments.
        config: Job configuration.
        secrets: Loaded secrets (if any).
        logger: Structured logger.

    Returns:
        Result dictionary with operation outcome.
    """
    logger.info("Executing operation", operation=operation)

    # TODO: Implement your operation logic here
    # Example operations:
    # - "fetch-api": Call external API and store results
    # - "notify": Send SNS notification
    # - "catalog-update": Update Glue Data Catalog

    return {
        "records_processed": 1,
        "summary": f"Operation '{operation}' completed",
    }


if __name__ == "__main__":
    main()
