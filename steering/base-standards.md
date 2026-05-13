---
inclusion: always
---

# Base Standards — AWS Data Engineering

These rules apply to ALL code generated while this Power is active.

## Naming Conventions

### Rule: Use configurable naming patterns
- Read naming patterns from `data-eng-config.yaml` under `naming.*Pattern`
- Default job pattern: `{project}-{pipeline}-{job}`
- Default S3 path: `s3://{bucket}/{layer}/{domain}/{table}/`
- Default stack: `{project}-{env}-{component}`
- NEVER hardcode names that should come from configuration

### Rule: Python naming
- Files: `snake_case.py`
- Classes: `PascalCase`
- Functions/variables: `snake_case`
- Constants: `UPPER_SNAKE_CASE`
- Private: prefix with `_`

### Rule: TypeScript naming (CDK)
- Files: `kebab-case.ts`
- Classes/Interfaces: `PascalCase`
- Functions/variables: `camelCase`
- Constants: `UPPER_SNAKE_CASE`

---

## Enterprise Tagging

### Rule: All CDK resources MUST be tagged
- Apply tags via CDK Aspect (EnterpriseTaggingAspect)
- Required tags: Environment, Project, Owner, CostCenter, DataClassification, Team, Pipeline, RetentionPolicy
- Tag values from `data-eng-config.yaml` under `tagging`
- Fail CDK synth if required tags are missing values

### Rule: Tag validation
- Environment: must match configured environment names
- DataClassification: must be public, internal, confidential, or restricted
- RetentionPolicy: must be 30d, 90d, 1y, 3y, 7y, or permanent

---

## Structured Logging

### Rule: All jobs MUST use structured JSON logging
- Use the StructuredLogger class from snippets/logging/
- Mandatory fields: timestamp, correlation_id, job_name, level, message
- Output format: JSON (one object per line)
- Log level: INFO default, configurable via argument

### Rule: No sensitive data in logs
- NEVER log passwords, tokens, API keys, or PII
- Redact patterns: password, secret, token, api_key, ssn, credit_card
- Use `logger.info()` not `print()`

### Rule: Log job lifecycle events
- Log job start with: job_name, environment, correlation_id, arguments (redacted)
- Log job completion with: records_processed, duration_ms, status
- Log errors with: error_type, error_details, stage

---

## Error Handling

### Rule: All jobs MUST implement categorized error handling
- Categories: TransientError, DataError, InfrastructureError, ConfigurationError
- TransientError: retry with exponential backoff (max 3 retries, base 1s)
- DataError: log, check threshold, continue or halt
- InfrastructureError: log, fail immediately
- ConfigurationError: log, fail immediately (no retry)

### Rule: Fail closed
- On unhandled error: deny/halt, never continue silently
- Always clean up resources in finally block
- Never swallow exceptions without logging

### Rule: Error threshold for data errors
- Default threshold: 1% of total records
- Below threshold: log warning, continue, report in metrics
- Above threshold: halt job, log all errors, fail with report

---

## Secrets Management

### Rule: NO hardcoded credentials
- NEVER put passwords, API keys, tokens, or secrets in code
- NEVER put secrets in configuration files
- Use AWS Secrets Manager for all credentials
- Use Glue Connections for database credentials
- Reference KMS keys by ARN/alias, never embed key material

### Rule: Access pattern
```python
# CORRECT
secret = boto3.client('secretsmanager').get_secret_value(SecretId='my-secret')

# WRONG - NEVER DO THIS
password = "my-secret-password"
```

---

## Dependency Management

### Rule: Pin all dependency versions
- Python: exact versions in requirements.txt (e.g., `boto3==1.34.0`)
- TypeScript: exact versions in package.json (e.g., `"aws-cdk-lib": "2.130.0"`)
- No `>=`, `~`, or `^` version ranges in production dependencies
- Lock files committed to version control

### Rule: No unused dependencies
- Only include packages actively used in code
- Remove commented-out or legacy dependencies
- Prefer standard library over external packages when equivalent

---

## Code Documentation

### Rule: Every function MUST have a docstring
```python
def transform_orders(df: DataFrame, date_filter: str) -> DataFrame:
    """Transform raw orders into silver-layer format.

    Applies type casting, deduplication, and null handling
    to prepare orders for downstream analytics.

    Args:
        df: Raw orders DataFrame from bronze layer.
        date_filter: ISO date string for partition filter.

    Returns:
        Cleaned DataFrame ready for silver layer write.

    Raises:
        DataError: If schema validation fails.
    """
```

### Rule: Type hints on all functions
- All function parameters must have type hints
- All return types must be annotated
- Use `Optional[]` for nullable parameters
- Use `dict`, `list`, `tuple` (lowercase) for Python 3.10+

### Rule: Inline comments for WHY, not WHAT
- Comment explains reasoning, not obvious code behavior
- Performance-critical sections: explain optimization choice
- Security-relevant sections: reference SECURITY rule
- Configuration points: explain what's configurable
