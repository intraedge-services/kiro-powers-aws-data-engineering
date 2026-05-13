# Business Logic Model — Unit 1: MVP

## 1. Wizard Flow Logic (Simple Mode)

### Flow Definition
```
START
  → Q1: "What is your project name?" (free text, validated: lowercase-kebab-case)
  → Q2: "What type of pipeline?" (batch-etl | data-quality | aggregation)
  → Q3: "What is your primary data source?" (s3 | rds | api | kinesis)
  → Q4: "What is your target?" (s3-datalake | redshift | athena-table)
  → Apply smart defaults based on answers
  → Generate data-eng-config.yaml
  → Scaffold project structure
END
```

### Smart Defaults (applied when user doesn't choose advanced)
| Setting | Default Value | Derived From |
|---|---|---|
| Environments | [dev, staging, prod] | Always |
| Glue version | 4.0 | Always |
| Python version | 3 | Always |
| Worker type | G.1X | Always |
| Number of workers | 2 (dev), 5 (staging), 10 (prod) | Environment |
| Job timeout | 60 minutes | Always |
| Bookmark | Enabled for batch-etl, disabled for aggregation | Q2 answer |
| Data lake layers | bronze, silver, gold | Always (medallion) |
| Logging | JSON with mandatory fields | Always |
| Error handling | Full resilience | Always |
| Tags | Enterprise defaults | Always |
| Unit tests | Enabled | Always |

### Validation Rules
- Project name: `^[a-z][a-z0-9-]{2,40}$` (lowercase, kebab-case, 3-41 chars)
- Pipeline type: Must be one of defined types
- Source/target: Must be supported combination

---

## 2. PySpark Glue Job Logic

### Job Lifecycle
```
INITIALIZE
  → Parse arguments (getResolvedOptions for essential args)
  → Load extended config from S3 (if complex job)
  → Initialize GlueContext with SparkConf
  → Initialize structured logger (JSON format)
  → Generate correlation ID
  → Log job start with metadata

EXECUTE
  → Read source data (with bookmark if incremental)
  → Apply schema validation (check against expected schema)
  → Transform data (business logic — user-provided)
  → Apply data quality checks (if configured)
  → Write to target (with partitioning)
  → Commit bookmark (if enabled)

FINALIZE
  → Log job completion metrics (records processed, duration, errors)
  → Publish CloudWatch custom metrics
  → Clean up resources

ERROR HANDLING (at each stage)
  → Categorize error (DataError | InfrastructureError | ConfigurationError | TransientError)
  → TransientError → retry with exponential backoff (max 3 retries)
  → DataError → log failed records, continue or halt based on threshold
  → InfrastructureError → log, fail job, alert
  → ConfigurationError → log, fail immediately (no retry)
```

### Argument Structure (Hybrid Pattern)
```python
# Essential args via getResolvedOptions (always present)
essential_args = [
    "JOB_NAME",           # Glue-provided
    "source_type",        # s3 | catalog | jdbc
    "target_path",        # S3 output path
    "environment",        # dev | staging | prod
    "correlation_id",     # For log tracing (optional, auto-generated if missing)
]

# Extended config from S3 (for complex jobs)
extended_config_path = f"s3://{config_bucket}/jobs/{job_name}/config.json"
# Contains: schema definitions, DQ rules, transformation params, thresholds
```

### Bookmark Management (Smart Defaults)
| Job Type | Bookmark Default | Override |
|---|---|---|
| Incremental ETL | Enabled | `--disable-bookmark` arg |
| Full refresh | Disabled | `--enable-bookmark` arg |
| Aggregation | Disabled | `--enable-bookmark` arg |
| Data quality scan | Disabled | N/A |

---

## 3. Python Shell Job Logic

### Job Lifecycle
```
INITIALIZE
  → Parse arguments (getResolvedOptions)
  → Initialize boto3 session (with region from args or env)
  → Initialize structured logger (same JSON format as PySpark)
  → Generate correlation ID
  → Load secrets from Secrets Manager (if needed)

EXECUTE
  → Perform operation (API call, file processing, notification, etc.)
  → Apply retry logic for external calls (exponential backoff)
  → Log progress at each step

FINALIZE
  → Log completion metrics
  → Clean up temporary resources

ERROR HANDLING
  → Same categorization as PySpark
  → Retry for transient (API timeouts, throttling)
  → Fail for permanent (auth errors, invalid config)
```

### Resource Configuration
| Setting | Value |
|---|---|
| Max DPU | 1 (or 0.0625 for minimal jobs) |
| Python version | 3.9+ |
| Max concurrent runs | 1 (configurable) |
| Timeout | 30 minutes (configurable) |

---

## 4. CDK Infrastructure Logic

### Construct Hierarchy
```
App
└── DataEngineeringStack (L2 + custom L3)
    ├── DataLakeConstruct (custom L3)
    │   ├── Bronze bucket (L2: s3.Bucket)
    │   ├── Silver bucket (L2: s3.Bucket)
    │   ├── Gold bucket (L2: s3.Bucket)
    │   └── Bucket policies + lifecycle rules
    ├── GlueJobConstruct (custom L3)
    │   ├── Glue Job definition (L2)
    │   ├── IAM Role (L2: iam.Role) — least privilege
    │   ├── Security Configuration (L2)
    │   └── CloudWatch Log Group
    ├── GlueCatalogConstruct (custom L3)
    │   ├── Database (L2)
    │   ├── Tables (L2) with schema
    │   └── Crawlers (if configured)
    └── TaggingAspect (CDK Aspect)
        └── Applies all required tags to every resource
```

### L3 Construct Design: DataLakeConstruct
```typescript
// Input props
interface DataLakeProps {
  projectName: string;
  environment: string;
  layers: DataLakeLayer[];  // bronze, silver, gold
  encryptionType: 'SSE-S3' | 'KMS';
  kmsKeyArn?: string;
  retentionDays: Record<string, number>;  // per layer
  accessLogging: boolean;
}

// Creates:
// - One bucket per layer with encryption, versioning, lifecycle
// - Bucket policies blocking public access
// - Access logging bucket (if enabled)
// - Outputs: bucket ARNs, names for cross-stack reference
```

### L3 Construct Design: GlueJobConstruct
```typescript
interface GlueJobProps {
  jobName: string;
  scriptPath: string;
  jobType: 'pyspark' | 'python-shell';
  workerType?: string;       // G.1X, G.2X, etc.
  numberOfWorkers?: number;
  timeout?: number;
  bookmarkEnabled: boolean;
  arguments: Record<string, string>;
  connections?: string[];
  securityConfiguration: string;
  tags: Record<string, string>;
}

// Creates:
// - Glue Job with security configuration
// - IAM Role with least-privilege (only S3 paths + catalog tables needed)
// - CloudWatch Log Group with retention
// - Optional: Trigger, Crawler
```

---

## 5. Configuration Schema Logic

### data-eng-config.yaml Validation
```yaml
# Schema definition (validated on generation and on load)
project:
  name: string (required, pattern: ^[a-z][a-z0-9-]{2,40}$)
  description: string (required, max 200 chars)
  owner: string (required, email format)
  team: string (required)

naming:
  jobPattern: string (default: "{project}-{pipeline}-{job}")
  s3PathPattern: string (default: "s3://{bucket}/{layer}/{domain}/{table}/")
  stackPattern: string (default: "{project}-{env}-{component}")

services:
  glue: boolean (default: true)
  s3DataLake: boolean (default: true)
  glueCatalog: boolean (default: true)

environments:
  - name: string (required)
    account: string (optional, AWS account ID)
    region: string (default: us-east-1)
    settings:
      workerType: string (default: G.1X)
      numberOfWorkers: number (default: 2)
      jobTimeout: number (default: 60)
      retentionDays: number (default: 30)

dataLake:
  architecture: string (default: "medallion")
  layers:
    - name: string (default: "bronze")
      purpose: string (default: "Raw source data, original format")
    - name: string (default: "silver")
      purpose: string (default: "Cleaned, typed, deduplicated")
    - name: string (default: "gold")
      purpose: string (default: "Business-ready aggregates and models")

tagging:
  required: [list of tag definitions]
  optional: [list of tag definitions]
  custom: [list of tag definitions]
  jobNamingPattern: string

observability:
  logging:
    format: "json"
    mandatoryFields: [timestamp, correlation_id, job_name, level, message]
  metrics:
    enabled: boolean (default: true)
    namespace: string (default: "{project}/GlueJobs")
```

---

## 6. Structured Logging Logic

### Mandatory Log Fields
| Field | Type | Source | Description |
|---|---|---|---|
| timestamp | ISO 8601 | System clock | When the log was emitted |
| correlation_id | UUID | Job arg or auto-generated | Traces across job execution |
| job_name | string | Glue JOB_NAME arg | Which job emitted the log |
| level | enum | Logger | INFO, WARNING, ERROR, CRITICAL |
| message | string | Code | Human-readable description |

### Optional Log Fields (included when relevant)
| Field | Type | When Included |
|---|---|---|
| records_processed | number | After read/write operations |
| duration_ms | number | After timed operations |
| error_type | string | On errors (DataError, InfrastructureError, etc.) |
| error_details | string | On errors |
| stage | string | During multi-stage jobs |
| source | string | When reading data |
| target | string | When writing data |

### Log Output Format
```json
{
  "timestamp": "2026-05-12T10:30:00.000Z",
  "correlation_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "job_name": "analytics-ingestion-raw-to-silver",
  "level": "INFO",
  "message": "Read 150000 records from source",
  "records_processed": 150000,
  "duration_ms": 4523,
  "stage": "extract",
  "source": "s3://datalake/bronze/sales/orders/"
}
```
