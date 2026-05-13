# Logical Components — Unit 1: MVP

## Overview
These are the logical infrastructure and code components that implement NFR patterns in the generated output.

---

## LC-01: Structured Logger

**NFR**: Observability (NFR-04), Security (SECURITY-03)
**Type**: Python utility class
**Location**: `snippets/logging/structured_logger.py`

**Responsibilities**:
- Initialize JSON logger with mandatory fields
- Emit structured log entries to stdout (CloudWatch captures)
- Redact sensitive patterns (passwords, tokens, PII)
- Track correlation ID across job execution
- Support log level configuration

**Interface**:
```python
class StructuredLogger:
    def __init__(self, job_name: str, correlation_id: str = None, level: str = "INFO")
    def info(self, message: str, **context) -> None
    def warning(self, message: str, **context) -> None
    def error(self, message: str, error_type: str = None, **context) -> None
    def critical(self, message: str, **context) -> None
    def with_context(self, **extra_fields) -> 'StructuredLogger'
```

---

## LC-02: Error Handler Framework

**NFR**: Reliability (NFR-02)
**Type**: Python utility classes (composable)
**Location**: `snippets/error-handling/`

**Components**:
| Class | Purpose | Criticality Level |
|---|---|---|
| BaseErrorHandler | Categorize + log errors | All |
| RetryHandler | Exponential backoff retry | Standard + Critical |
| CircuitBreaker | Prevent cascade failures | Critical only |
| DeadLetterHandler | Persist failed records | Critical only |
| PartialSuccessHandler | Track partial completion | Critical only |

**Assembly Pattern**:
```python
# Critical job
handler = ErrorHandlerChain([
    BaseErrorHandler(logger),
    RetryHandler(max_retries=3),
    CircuitBreaker(threshold=5),
    DeadLetterHandler(dlq_path="s3://..."),
])

# Standard job
handler = ErrorHandlerChain([
    BaseErrorHandler(logger),
    RetryHandler(max_retries=3),
])
```

---

## LC-03: Metrics Emitter

**NFR**: Observability (NFR-04)
**Type**: Python utility class
**Location**: `snippets/observability/metrics_emitter.py`

**Responsibilities**:
- Emit custom CloudWatch metrics
- Batch metric submissions for efficiency
- Support custom dimensions (JobName, Environment, ErrorType)
- Flush metrics on job completion

**Interface**:
```python
class MetricsEmitter:
    def __init__(self, namespace: str, dimensions: dict)
    def emit(self, metric_name: str, value: float, unit: str) -> None
    def emit_records_processed(self, count: int) -> None
    def emit_job_duration(self, seconds: float) -> None
    def emit_error_count(self, count: int, error_type: str) -> None
    def flush(self) -> None
```

---

## LC-04: Configuration Loader

**NFR**: Maintainability (NFR-06)
**Type**: Python utility class
**Location**: `snippets/config/config_loader.py`

**Responsibilities**:
- Parse Glue job arguments (getResolvedOptions)
- Load extended config from S3 (for complex jobs)
- Merge configuration layers
- Validate required arguments
- Provide typed access to configuration values

**Interface**:
```python
class ConfigLoader:
    def __init__(self, args: list, required_args: list = None)
    def get(self, key: str, default: Any = None) -> Any
    def get_required(self, key: str) -> Any
    def load_extended_config(self, s3_path: str) -> dict
    def get_environment(self) -> str
    def get_correlation_id(self) -> str
```

---

## LC-05: Data Quality Checker

**NFR**: Reliability (NFR-02), Performance (NFR-01)
**Type**: Python utility class
**Location**: `snippets/data-quality/dq_checker.py`

**Responsibilities**:
- Validate DataFrame schema against expected definition
- Check null constraints on required columns
- Check uniqueness constraints on key columns
- Check value ranges and business rules
- Report results as metrics
- Halt or continue based on threshold configuration

**Interface**:
```python
class DataQualityChecker:
    def __init__(self, logger: StructuredLogger, metrics: MetricsEmitter)
    def check_schema(self, df: DataFrame, expected_schema: StructType) -> DQResult
    def check_nulls(self, df: DataFrame, columns: list) -> DQResult
    def check_uniqueness(self, df: DataFrame, key_columns: list) -> DQResult
    def check_range(self, df: DataFrame, column: str, min_val, max_val) -> DQResult
    def evaluate_results(self, results: list, threshold: float) -> bool
```

---

## LC-06: Data Masker

**NFR**: Security (NFR-03)
**Type**: Python utility class
**Location**: `snippets/security/data_masker.py`

**Responsibilities**:
- Mask PII columns using configurable strategies
- Support multiple masking strategies (hash, redact, tokenize, partial)
- Preserve data types after masking
- Log masking operations for audit

**Interface**:
```python
class DataMasker:
    def __init__(self, logger: StructuredLogger)
    def mask_column(self, df: DataFrame, column: str, strategy: str) -> DataFrame
    def mask_columns(self, df: DataFrame, config: dict) -> DataFrame
    # Strategies: "hash" | "redact" | "tokenize" | "partial_mask"
```

---

## LC-07: Audit Logger

**NFR**: Security (NFR-03, SECURITY-14)
**Type**: Python utility class
**Location**: `snippets/security/audit_logger.py`

**Responsibilities**:
- Log data access events (who read what, when)
- Log data write events (who wrote what, where)
- Log configuration changes
- Emit to CloudWatch in structured format
- Include correlation ID for tracing

**Interface**:
```python
class AuditLogger:
    def __init__(self, logger: StructuredLogger, job_name: str)
    def log_data_access(self, source: str, record_count: int) -> None
    def log_data_write(self, target: str, record_count: int) -> None
    def log_schema_change(self, table: str, change_type: str) -> None
```

---

## LC-08: CDK Tagging Aspect

**NFR**: Security (NFR-03), Maintainability (NFR-06)
**Type**: CDK Aspect (TypeScript)
**Location**: `templates/reference/cdk/glue-stack/lib/tagging-aspect.ts`

**Responsibilities**:
- Apply all required tags to every resource in stack
- Resolve tag values from configuration
- Validate required tags are present
- Fail CDK synth if required tags missing

**Interface**:
```typescript
class EnterpriseTaggingAspect implements IAspect {
  constructor(private readonly config: TaggingConfig) {}
  visit(node: IConstruct): void {
    // Apply tags to all taggable resources
    // Validate required tags have values
  }
}
```

---

## LC-09: CDK DataLake Construct (L3)

**NFR**: Security (NFR-03, SECURITY-01), Maintainability (NFR-06)
**Type**: CDK L3 Construct (TypeScript)
**Location**: `templates/reference/cdk/s3-datalake/lib/data-lake-construct.ts`

**Responsibilities**:
- Create S3 buckets for each data lake layer (bronze/silver/gold)
- Apply encryption (SSE-S3 or KMS)
- Block public access
- Configure lifecycle rules per layer
- Enable access logging
- Apply enterprise tags

**Interface**:
```typescript
class DataLakeConstruct extends Construct {
  constructor(scope: Construct, id: string, props: DataLakeProps)
  public readonly bronzeBucket: s3.Bucket;
  public readonly silverBucket: s3.Bucket;
  public readonly goldBucket: s3.Bucket;
}
```

---

## LC-10: CDK GlueJob Construct (L3)

**NFR**: Security (NFR-03, SECURITY-06), Performance (NFR-01)
**Type**: CDK L3 Construct (TypeScript)
**Location**: `templates/reference/cdk/glue-stack/lib/glue-job-construct.ts`

**Responsibilities**:
- Create Glue Job with security configuration
- Create least-privilege IAM role
- Configure worker type and count per environment
- Set up CloudWatch log group with retention
- Apply enterprise tags
- Configure bookmark settings

**Interface**:
```typescript
class GlueJobConstruct extends Construct {
  constructor(scope: Construct, id: string, props: GlueJobProps)
  public readonly job: glue.CfnJob;
  public readonly role: iam.Role;
  public readonly logGroup: logs.LogGroup;
}
```

---

## LC-11: CDK Observability Construct

**NFR**: Observability (NFR-04)
**Type**: CDK L3 Construct (TypeScript)
**Location**: `templates/reference/cdk/glue-stack/lib/observability-construct.ts`

**Responsibilities**:
- Create CloudWatch dashboard with standard widgets
- Create alarms for job failures and timeouts
- Configure SNS topic for notifications
- Set up metric filters on log groups

**Interface**:
```typescript
class ObservabilityConstruct extends Construct {
  constructor(scope: Construct, id: string, props: ObservabilityProps)
  public readonly dashboard: cloudwatch.Dashboard;
  public readonly alarmTopic: sns.Topic;
}
```

---

## Component Dependency Map

```
LC-04 (ConfigLoader)
  ↓ used by
LC-01 (StructuredLogger) ←── used by all other components
  ↓ used by
LC-02 (ErrorHandler) + LC-03 (Metrics) + LC-05 (DQ) + LC-06 (Masker) + LC-07 (Audit)

CDK Layer:
LC-08 (TaggingAspect) ←── applied to all stacks
LC-09 (DataLake) + LC-10 (GlueJob) + LC-11 (Observability) ←── composed in main stack
```

---

## Security Compliance Summary

| SECURITY Rule | Component | Status |
|---|---|---|
| SECURITY-01 | LC-09 (DataLake), LC-10 (GlueJob) | Compliant — encryption at rest/transit |
| SECURITY-03 | LC-01 (Logger), LC-07 (Audit) | Compliant — structured logging, no PII |
| SECURITY-06 | LC-10 (GlueJob) | Compliant — least-privilege IAM |
| SECURITY-09 | LC-04 (ConfigLoader) | Compliant — secrets via Secrets Manager |
| SECURITY-10 | Tech stack decisions | Compliant — pinned versions |
| SECURITY-11 | All components | Compliant — security in dedicated modules |
| SECURITY-14 | LC-03 (Metrics), LC-11 (Observability) | Compliant — alerting configured |
| SECURITY-15 | LC-02 (ErrorHandler) | Compliant — fail-safe, resource cleanup |
| SECURITY-02 | N/A | N/A — no network intermediaries in Power |
| SECURITY-04 | N/A | N/A — no web application |
| SECURITY-05 | N/A | N/A — no API endpoints |
| SECURITY-07 | N/A | N/A — no network config in Power itself |
| SECURITY-08 | N/A | N/A — no application access control |
| SECURITY-12 | N/A | N/A — no user authentication |
| SECURITY-13 | N/A | N/A — no deserialization of untrusted data |
