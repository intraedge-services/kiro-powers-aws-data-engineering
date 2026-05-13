# Structured Logger

JSON-formatted structured logging for all Glue jobs.

## Usage
```python
from common.logging import StructuredLogger

logger = StructuredLogger(job_name="my-job", correlation_id="abc-123")
logger.info("Processing started", records=1000)
logger.error("Failed to read", error_type="InfrastructureError", source="s3://...")
```

## Output Format
```json
{"timestamp": "2024-01-15T10:30:00.000Z", "correlation_id": "abc-123", "job_name": "my-job", "level": "INFO", "message": "Processing started", "records": 1000}
```
