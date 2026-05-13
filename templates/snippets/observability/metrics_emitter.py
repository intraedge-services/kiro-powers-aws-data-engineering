"""CloudWatch custom metrics emitter for Glue jobs.

Emits job-level metrics: records processed, duration, errors.
Batches metric submissions for efficiency.
"""

import time
from typing import Any, Optional

import boto3


class MetricsEmitter:
    """Emit custom CloudWatch metrics for Glue job monitoring.

    Args:
        namespace: CloudWatch metric namespace.
        dimensions: Default dimensions for all metrics.
    """

    def __init__(self, namespace: str, dimensions: dict[str, str]) -> None:
        self.namespace = namespace
        self.dimensions = [{"Name": k, "Value": v} for k, v in dimensions.items()]
        self._client = boto3.client("cloudwatch")
        self._start_time = time.time()
        self._batch: list[dict] = []

    def emit(self, metric_name: str, value: float, unit: str) -> None:
        """Add a metric to the batch.

        Args:
            metric_name: Name of the metric.
            value: Metric value.
            unit: CloudWatch unit (Count, Seconds, Percent, etc.).
        """
        self._batch.append({
            "MetricName": metric_name,
            "Value": value,
            "Unit": unit,
            "Dimensions": self.dimensions,
        })

    def emit_records_processed(self, count: int) -> None:
        """Emit records processed metric."""
        self.emit("RecordsProcessed", float(count), "Count")

    def emit_job_duration(self, seconds: float) -> None:
        """Emit job duration metric."""
        self.emit("JobDuration", seconds, "Seconds")

    def emit_job_duration_from_start(self) -> None:
        """Emit job duration calculated from start time."""
        duration = time.time() - self._start_time
        self.emit_job_duration(duration)

    def emit_error_count(self, count: int, error_type: str) -> None:
        """Emit error count metric with error type dimension."""
        dimensions = self.dimensions + [{"Name": "ErrorType", "Value": error_type}]
        self._batch.append({
            "MetricName": "ErrorCount",
            "Value": float(count),
            "Unit": "Count",
            "Dimensions": dimensions,
        })

    def flush(self) -> None:
        """Send all batched metrics to CloudWatch.

        Sends in batches of 20 (CloudWatch API limit).
        """
        if not self._batch:
            return

        # CloudWatch accepts max 20 metrics per put_metric_data call
        for i in range(0, len(self._batch), 20):
            batch = self._batch[i:i + 20]
            try:
                self._client.put_metric_data(
                    Namespace=self.namespace,
                    MetricData=batch,
                )
            except Exception:
                # Don't fail the job if metrics emission fails
                pass

        self._batch = []
