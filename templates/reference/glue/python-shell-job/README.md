# Python Shell Glue Job Template

## Overview
Lightweight Python Shell job for non-Spark operations:
- API calls and data fetching
- Small file processing
- Notifications and alerts
- Data catalog operations
- Secrets rotation

## Features
- Structured JSON logging (same format as PySpark jobs)
- Retry logic with exponential backoff for external calls
- Secrets Manager integration (no hardcoded credentials)
- boto3 session management
- Error categorization and handling

## Files
- `src/main_job.py` — Main job entry point
- `tests/test_main_job.py` — Unit tests
- `requirements.txt` — Pinned dependencies

## Configuration
- Max DPU: 1 (or 0.0625 for minimal jobs)
- Python version: 3.9+
- Timeout: 30 minutes (configurable)
