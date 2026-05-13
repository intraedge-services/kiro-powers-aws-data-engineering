# PySpark Glue Job Template

## Overview
Production-ready PySpark Glue job with full best practices:
- Structured JSON logging with correlation IDs
- Full resilience error handling (categorized exceptions, retry, thresholds)
- Performance optimization (pushdown predicates, partition pruning)
- Smart bookmark management
- Data quality checks
- CloudWatch custom metrics
- Configurable via arguments + S3 config

## Files
- `src/main_job.py` — Main job entry point
- `src/transformations.py` — Business logic (customize this)
- `tests/test_main_job.py` — Unit tests with mocked Spark
- `tests/conftest.py` — pytest fixtures
- `requirements.txt` — Pinned dependencies
- `pyproject.toml` — Tool configuration (ruff, mypy, pytest)

## Usage
1. Copy this template to your project's `src/jobs/{job-name}/` directory
2. Modify `transformations.py` with your business logic
3. Update arguments in `main_job.py` for your source/target
4. Run tests: `pytest tests/`
5. Deploy via CDK (see `templates/reference/cdk/glue-stack/`)

## Configuration
The job reads configuration from:
1. Glue job arguments (essential: source_type, target_path, environment)
2. Optional S3 config file (for complex jobs with many parameters)
