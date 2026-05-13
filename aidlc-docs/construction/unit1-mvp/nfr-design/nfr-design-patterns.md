# NFR Design Patterns — Unit 1: MVP

## Overview
This document maps NFR requirements to concrete design patterns implemented in the Power's steering files, templates, and snippets.

---

## Pattern 1: Performance Optimization Pattern

### Implementation in Steering (glue-patterns.md)
```markdown
## Performance Rules

### RULE: Always apply pushdown predicates
When reading from JDBC or Catalog sources, push filters to the source:
- Use `push_down_predicate` parameter in `from_catalog()`
- Use WHERE clause in JDBC connection options
- NEVER filter after full table load

### RULE: Partition pruning
When reading partitioned S3 data:
- Specify partition filter in `from_catalog()` or path glob
- NEVER read all partitions then filter in Spark

### RULE: Broadcast joins
When joining with tables < 100MB:
- Use `broadcast()` hint on the small table
- Document the size assumption in a comment

### RULE: Columnar projection
- Select only needed columns immediately after read
- NEVER pass full schema through pipeline stages

### RULE: Write optimization
- Repartition before write (match target partition count)
- Use coalesce() for small outputs (avoid many small files)
- Set appropriate Parquet row group size
```

### Implementation in Templates (reference/glue/pyspark-job/)
```python
# Performance patterns baked into reference implementation:
# 1. Pushdown predicate in source read
# 2. Column selection immediately after read
# 3. Broadcast hint for dimension joins
# 4. Repartition before write
# 5. DPU sizing comments
```

---

## Pattern 2: Resilience Pattern (Configurable)

### Implementation in Snippets (snippets/error-handling/)

#### Base Error Handler (all jobs)
```python
# snippets/error-handling/base_error_handler.py
class ErrorCategory(Enum):
    TRANSIENT = "transient"       # Retry
    DATA = "data"                 # Log + threshold check
    INFRASTRUCTURE = "infra"     # Fail immediately
    CONFIGURATION = "config"     # Fail immediately

class BaseErrorHandler:
    def categorize(self, error: Exception) -> ErrorCategory: ...
    def handle(self, error: Exception, context: dict) -> None: ...
```

#### Retry Pattern (standard + critical jobs)
```python
# snippets/error-handling/retry_handler.py
class RetryHandler:
    def __init__(self, max_retries=3, base_delay=1.0): ...
    def execute_with_retry(self, operation, *args, **kwargs): ...
    # Exponential backoff: delay = base * 2^attempt + jitter
```

#### Circuit Breaker (critical jobs only)
```python
# snippets/error-handling/circuit_breaker.py
class CircuitBreaker:
    def __init__(self, failure_threshold=5, recovery_timeout=60): ...
    def call(self, operation, *args, **kwargs): ...
    # States: CLOSED → OPEN → HALF_OPEN → CLOSED
```

#### Dead Letter Queue (critical jobs only)
```python
# snippets/error-handling/dead_letter_handler.py
class DeadLetterHandler:
    def __init__(self, dlq_path: str): ...
    def send_to_dlq(self, record: dict, error: Exception): ...
    # Writes failed records to S3 DLQ path with error metadata
```

### Criticality-Based Assembly
The steering file guides the AI to include appropriate patterns based on job criticality:
```markdown
## Reliability Assembly Rules

IF job.criticality == "critical":
  Include: BaseErrorHandler + RetryHandler + CircuitBreaker + DeadLetterHandler
  
IF job.criticality == "standard":
  Include: BaseErrorHandler + RetryHandler
  
IF job.criticality == "low":
  Include: BaseErrorHandler only
```

---

## Pattern 3: Security Layering Pattern

### Layer 1: Encryption (Always — CDK)
```typescript
// In GlueJobConstruct (cdk-patterns.md enforces)
const securityConfig = new glue.SecurityConfiguration(this, 'SecurityConfig', {
  s3Encryption: { mode: S3EncryptionMode.KMS, kmsKey: key },
  cloudWatchEncryption: { mode: CloudWatchEncryptionMode.KMS, kmsKey: key },
  jobBookmarksEncryption: { mode: JobBookmarksEncryptionMode.CLIENT_SIDE_KMS, kmsKey: key },
});
```

### Layer 2: IAM Least Privilege (Always — CDK)
```typescript
// In GlueJobConstruct (cdk-patterns.md enforces)
const role = new iam.Role(this, 'JobRole', {
  assumedBy: new iam.ServicePrincipal('glue.amazonaws.com'),
});
// Grant ONLY specific S3 paths + specific Catalog tables
role.addToPolicy(new iam.PolicyStatement({
  actions: ['s3:GetObject', 's3:ListBucket'],
  resources: [sourceBucket.arnForObjects(sourcePath)],
}));
```

### Layer 3: VPC + Security Groups (When configured)
```typescript
// In GlueJobConstruct (when VPC connection needed)
const connection = new glue.Connection(this, 'VpcConnection', {
  type: glue.ConnectionType.NETWORK,
  subnet: vpc.privateSubnets[0],
  securityGroups: [securityGroup],
});
```

### Layer 4: Data Masking (When processing sensitive data)
```python
# snippets/security/data-masking.py
class DataMasker:
    def mask_pii(self, df: DataFrame, columns: list, strategy: str) -> DataFrame: ...
    # Strategies: hash, redact, tokenize, partial_mask
```

### Layer 5: Audit Logging (Always)
```python
# snippets/security/audit-logging.py
class AuditLogger:
    def log_data_access(self, source: str, records: int, user: str): ...
    def log_data_write(self, target: str, records: int, user: str): ...
    # Emits structured audit events to CloudWatch
```

---

## Pattern 4: Observability Pattern

### Structured Logging (All Jobs)
```python
# snippets/logging/structured_logger.py
class StructuredLogger:
    def __init__(self, job_name: str, correlation_id: str): ...
    def info(self, message: str, **kwargs): ...
    def error(self, message: str, error_type: str, **kwargs): ...
    # Output: JSON with mandatory fields + optional context
```

### Custom Metrics (All Jobs)
```python
# snippets/observability/metrics_emitter.py
class MetricsEmitter:
    def __init__(self, namespace: str, job_name: str, environment: str): ...
    def emit_records_processed(self, count: int): ...
    def emit_job_duration(self, seconds: float): ...
    def emit_error_count(self, count: int, error_type: str): ...
    # Uses boto3 CloudWatch put_metric_data
```

### Dashboard (CDK — per project)
```typescript
// In ObservabilityConstruct (cdk-patterns.md)
const dashboard = new cloudwatch.Dashboard(this, 'GlueJobDashboard', {
  widgets: [
    // Job execution timeline
    // Records processed trend
    // Average duration
    // Error rate
    // Active alarms
  ],
});
```

### Alerting (CDK — per project)
```typescript
// In ObservabilityConstruct
const failureAlarm = new cloudwatch.Alarm(this, 'JobFailureAlarm', {
  metric: jobFailureMetric,
  threshold: 1,
  evaluationPeriods: 1,
  alarmActions: [snsTopic],
});
```

---

## Pattern 5: Configuration Layering Pattern

### Layer Resolution Order
```
1. Power defaults (templates/config/tagging-defaults.yaml)
     ↓ overridden by
2. Team config (.kiro/data-eng-team-config.yaml)
     ↓ overridden by
3. Project config (data-eng-config.yaml)
     ↓ overridden by
4. Environment-specific (environments[env].settings)
     ↓ overridden by
5. Job-specific (jobs[name].settings)
```

### Implementation in Steering (base-standards.md)
```markdown
## Configuration Resolution Rules

When generating code that uses configuration values:
1. Check if value is defined at job level → use it
2. Else check environment level → use it
3. Else check project level → use it
4. Else check team config → use it
5. Else use Power default

NEVER hardcode values that should come from configuration.
```

---

## Pattern 6: Template Layering Pattern

### Base Layer (shared across all templates)
```
templates/snippets/
├── logging/structured_logger.py        # Used by ALL jobs
├── error-handling/base_error_handler.py # Used by ALL jobs
├── config/config_loader.py             # Used by ALL jobs
└── config/argument_parser.py           # Used by ALL jobs
```

### Domain Layer (service-specific)
```
templates/reference/glue/pyspark-job/
├── src/main_job.py                     # Imports from base layer
├── src/transformations.py              # Job-specific logic placeholder
└── tests/test_main_job.py             # Tests for this template
```

### Environment Layer (deployment-specific)
```
templates/config/
├── environments.yaml                   # Environment definitions
└── data-eng-config.template.yaml      # Project config with env sections
```

### Customization Layer (team overrides)
```
.kiro/overrides/data-engineering/       # In user's workspace
├── snippets/logging/                   # Override logging pattern
└── templates/glue/                     # Override job template
```
