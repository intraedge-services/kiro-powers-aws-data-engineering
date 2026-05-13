# Business Rules — Unit 1: MVP

## BR-01: Naming Convention Enforcement

### Rule
All generated resource names MUST follow the pattern defined in `data-eng-config.yaml` under `naming.*Pattern`.

### Default Patterns
| Resource Type | Default Pattern | Example |
|---|---|---|
| Glue Job | `{project}-{pipeline}-{job}` | `analytics-ingestion-raw-to-silver` |
| S3 Path | `s3://{bucket}/{layer}/{domain}/{table}/` | `s3://analytics-datalake/bronze/sales/orders/` |
| CDK Stack | `{project}-{env}-{component}` | `analytics-prod-glue-stack` |
| IAM Role | `{project}-{env}-{job}-role` | `analytics-dev-customer-etl-role` |
| Log Group | `/aws/glue/{job-name}` | `/aws/glue/analytics-ingestion-raw-to-silver` |
| Security Config | `{project}-{env}-security-config` | `analytics-prod-security-config` |

### Validation
- Pattern variables must be resolvable from config
- Generated names must be valid AWS resource names (length limits, character restrictions)
- Names must be unique within the account/region

---

## BR-02: Tagging Enforcement

### Rule
ALL generated CDK resources MUST be tagged with required enterprise tags. Missing required tags is a validation failure.

### Required Tags (Enterprise Defaults)
| Tag Key | Source | Validation |
|---|---|---|
| Environment | CDK context / deployment target | Must be one of configured environments |
| Project | data-eng-config.yaml → project.name | Must match project name |
| Owner | data-eng-config.yaml → project.owner | Must be valid email |
| CostCenter | data-eng-config.yaml → tagging.required | Must be non-empty |
| DataClassification | data-eng-config.yaml → tagging.required | Must be: public, internal, confidential, restricted |
| Compliance | data-eng-config.yaml → tagging.required | Must be non-empty |
| Team | data-eng-config.yaml → project.team | Must be non-empty |
| Pipeline | Derived from job/pipeline name | Auto-populated |
| RetentionPolicy | data-eng-config.yaml → tagging.required | Must be: 30d, 90d, 1y, 3y, 7y, permanent |

### Implementation
- CDK Aspect applies tags to ALL resources in stack
- Tag values sourced from config file
- Validation runs at `cdk synth` time
- Custom tags addable via `tagging.custom` in config

---

## BR-03: Security Configuration

### Rule
ALL Glue jobs MUST have a security configuration that enforces encryption.

### Security Requirements
| Requirement | Implementation |
|---|---|
| S3 encryption at rest | SSE-S3 (default) or KMS (if specified) |
| S3 encryption in transit | HTTPS enforced via bucket policy |
| CloudWatch log encryption | KMS encryption on log group |
| Job bookmark encryption | Enabled in security configuration |
| Glue Data Catalog encryption | Enabled |
| No public S3 access | `BlockPublicAccess.BLOCK_ALL` on all buckets |

### IAM Least Privilege Rules
- Job role gets ONLY: read from source paths, write to target paths, access to specific catalog tables
- No `s3:*` or `glue:*` wildcard permissions
- No `Resource: "*"` unless API doesn't support resource-level permissions (documented exception)
- Separate read and write policy statements

---

## BR-04: Error Handling Rules

### Rule
ALL generated Glue jobs MUST implement the full resilience error handling pattern.

### Error Categories
| Category | Examples | Handling |
|---|---|---|
| TransientError | Network timeout, throttling, S3 503 | Retry with exponential backoff (base=1s, max=3 retries) |
| DataError | Schema mismatch, null in required field, invalid format | Log failed record, continue if below threshold, halt if above |
| InfrastructureError | Permission denied, resource not found, service unavailable | Log, fail job immediately, trigger alert |
| ConfigurationError | Missing argument, invalid config, bad path | Log, fail immediately (no retry) |

### Threshold Rules
- Data error threshold: configurable (default: 1% of total records)
- Below threshold: log warnings, continue processing, report in metrics
- Above threshold: halt job, log all errors, fail with detailed report
- All errors: include correlation_id for tracing

### Retry Logic
```
attempt = 0
max_retries = 3
base_delay = 1.0  # seconds

while attempt < max_retries:
    try:
        execute_operation()
        break
    except TransientError:
        attempt += 1
        delay = base_delay * (2 ** attempt) + random_jitter()
        log.warning(f"Transient error, retry {attempt}/{max_retries} after {delay}s")
        sleep(delay)
else:
    raise InfrastructureError("Max retries exceeded")
```

---

## BR-05: Bookmark Management Rules

### Rule
Job bookmarks follow smart defaults based on job type, with override capability.

### Default Behavior
| Job Configuration | Bookmark Default | Rationale |
|---|---|---|
| Source: S3 with partitions | Enabled | Incremental reads by partition |
| Source: JDBC | Enabled | Incremental by timestamp/ID column |
| Source: Catalog table | Enabled | Track processed data |
| Full refresh job | Disabled | Reads all data every run |
| Aggregation job | Disabled | Recomputes from source |
| Data quality scan | Disabled | Scans all data |

### Override Mechanism
- Job argument `--bookmark-mode`: `enabled`, `disabled`, `pause`
- Pause: temporarily stops bookmark advancement (useful for reprocessing)
- Reset: separate operation via AWS CLI/API (not in job code)

---

## BR-06: Data Lake Layer Rules (Medallion)

### Rule
Data lake follows medallion architecture (bronze/silver/gold) with clear transformation rules per layer.

### Layer Definitions
| Layer | Name | Purpose | Format | Schema | Partitioning |
|---|---|---|---|---|---|
| Bronze | Raw/Landing | Source data in original format | Source format (JSON, CSV, Parquet) | Schema-on-read | By ingestion date (year/month/day) |
| Silver | Cleaned/Conformed | Cleaned, typed, deduplicated | Parquet (always) | Enforced schema | By business key (configurable) |
| Gold | Business/Aggregated | Business-ready models and aggregates | Parquet (always) | Enforced schema | By business dimension (configurable) |

### Transformation Rules
| Transition | Transformations Applied |
|---|---|
| Bronze → Silver | Type casting, null handling, deduplication, schema validation, timestamp normalization |
| Silver → Gold | Aggregation, joins, business calculations, denormalization, metric computation |

### Naming Convention
- Bucket: `{project}-{env}-{layer}` (e.g., `analytics-prod-bronze`)
- Path: `{layer}/{domain}/{table}/{partition}/` (e.g., `bronze/sales/orders/year=2024/month=05/`)

---

## BR-07: Configuration Validation Rules

### Rule
`data-eng-config.yaml` MUST pass schema validation before any scaffolding or deployment.

### Validation Rules
| Field | Rule | Error Message |
|---|---|---|
| project.name | Pattern: `^[a-z][a-z0-9-]{2,40}$` | "Project name must be lowercase kebab-case, 3-41 characters" |
| project.owner | Valid email format | "Owner must be a valid email address" |
| environments | At least 1 environment defined | "At least one environment must be configured" |
| environments[].name | Unique, lowercase, alphanumeric | "Environment names must be unique and lowercase" |
| tagging.required | All required tags have non-empty values | "Required tag '{tag}' must have a value" |
| dataLake.layers | At least 1 layer defined | "At least one data lake layer must be configured" |
| naming patterns | All variables resolvable | "Naming pattern contains unresolvable variable: {var}" |

---

## BR-08: Steering File Activation Rules

### Rule
Steering files activate based on file patterns. Only relevant steering loads into context.

### Activation Matrix
| Steering File | Inclusion | File Match Pattern | Activates When |
|---|---|---|---|
| base-standards.md | always | N/A | Always active when Power is activated |
| glue-patterns.md | fileMatch | `**/glue/**`, `**/*_job.py`, `**/*_etl.py` | Working on Glue job files |
| cdk-patterns.md | fileMatch | `**/cdk/**`, `**/infra/**`, `**/*.construct.ts`, `**/*-stack.ts` | Working on CDK infrastructure |

### Rule Precedence
1. base-standards.md rules always apply (foundation)
2. Domain overlays add domain-specific rules (additive, not overriding)
3. If conflict between base and overlay: base wins (safety)
4. Team overrides (Unit 3) can override both (highest priority)

---

## BR-09: Secrets Management Rules

### Rule
NO credentials, API keys, or secrets in generated code or configuration files.

### Implementation
| Secret Type | Storage | Access Pattern |
|---|---|---|
| Database credentials | AWS Secrets Manager | `boto3.client('secretsmanager').get_secret_value()` |
| API keys | AWS Secrets Manager | Same as above |
| Connection strings | Glue Connection | Referenced by connection name in job config |
| Encryption keys | AWS KMS | Referenced by key ARN/alias in CDK |
| Environment variables | Never for secrets | Only for non-sensitive config (region, env name) |

### Validation
- No string matching patterns: `password=`, `secret=`, `api_key=`, `token=` in generated code
- No hardcoded ARNs containing account IDs in templates (use CDK references)
- Secrets Manager access included in IAM role only when job needs it

---

## BR-10: Unit Test Generation Rules

### Rule
Every generated Glue job MUST have a corresponding unit test file.

### Test Structure
| Job File | Test File | Test Scope |
|---|---|---|
| `src/jobs/{name}_job.py` | `tests/unit/test_{name}_job.py` | Transformation logic |
| `src/common/logging.py` | `tests/unit/test_logging.py` | Logger initialization, format |
| `src/common/error_handling.py` | `tests/unit/test_error_handling.py` | Error categorization, retry |

### Test Requirements
- Use mocked SparkSession (no real Spark cluster)
- Test core transformation functions in isolation
- Test error handling paths (each error category)
- Test argument parsing (valid and invalid inputs)
- Provide sample data fixtures (small, representative datasets)
- Execute in < 10 seconds (no external dependencies)
- Use pytest with clear test names: `test_{function}_{scenario}_{expected_result}`
