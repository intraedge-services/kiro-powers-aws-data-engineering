# Domain Entities — Unit 1: MVP

## Entity Overview

These entities represent the domain model for the Power's configuration and template system. They are not runtime objects but rather the data structures that drive code generation.

---

## E1: ProjectConfiguration

**Purpose**: Root configuration entity that drives all scaffolding and generation.

```yaml
ProjectConfiguration:
  properties:
    project: ProjectMetadata
    naming: NamingConventions
    services: ServiceSelection
    environments: Environment[]
    dataLake: DataLakeConfig
    tagging: TaggingConfig
    observability: ObservabilityConfig
  source: data-eng-config.yaml
  lifecycle: Created by wizard, read by steering/templates
```

---

## E2: ProjectMetadata

**Purpose**: Core project identification.

```yaml
ProjectMetadata:
  properties:
    name: string          # kebab-case, 3-41 chars
    description: string   # max 200 chars
    owner: string         # email format
    team: string          # team identifier
  validation:
    name: "^[a-z][a-z0-9-]{2,40}$"
    owner: email format
    description: max 200 chars
```

---

## E3: NamingConventions

**Purpose**: Configurable naming patterns for all generated resources.

```yaml
NamingConventions:
  properties:
    jobPattern: string        # default: "{project}-{pipeline}-{job}"
    s3PathPattern: string     # default: "s3://{bucket}/{layer}/{domain}/{table}/"
    stackPattern: string      # default: "{project}-{env}-{component}"
    rolePattern: string       # default: "{project}-{env}-{job}-role"
    logGroupPattern: string   # default: "/aws/glue/{job-name}"
  variables:
    project: from ProjectMetadata.name
    pipeline: user-provided per job
    job: user-provided per job
    env: from Environment.name
    bucket: derived from project + env + layer
    layer: from DataLakeLayer.name
    domain: user-provided per table
    table: user-provided per table
    component: derived from CDK construct type
```

---

## E4: ServiceSelection

**Purpose**: Which AWS services are included in the project.

```yaml
ServiceSelection:
  properties:
    glue: boolean           # default: true (always in MVP)
    s3DataLake: boolean     # default: true
    glueCatalog: boolean    # default: true
  constraints:
    - glue must be true (MVP requirement)
    - glueCatalog requires glue
    - s3DataLake is independent
```

---

## E5: Environment

**Purpose**: Environment-specific configuration.

```yaml
Environment:
  properties:
    name: string            # dev, staging, prod (or custom)
    account: string?        # AWS account ID (optional)
    region: string          # default: us-east-1
    settings: EnvironmentSettings
  constraints:
    - At least 1 environment required
    - Names must be unique
    - Names must be lowercase alphanumeric + hyphens
```

---

## E6: EnvironmentSettings

**Purpose**: Environment-specific resource configuration.

```yaml
EnvironmentSettings:
  properties:
    workerType: string      # G.1X, G.2X, G.4X, G.8X
    numberOfWorkers: number # 2-100
    jobTimeout: number      # minutes, 1-2880
    retentionDays: number   # log/data retention, 1-3650
    maxConcurrentRuns: number # 1-50
  defaults:
    dev: { workerType: G.1X, numberOfWorkers: 2, jobTimeout: 60, retentionDays: 30 }
    staging: { workerType: G.1X, numberOfWorkers: 5, jobTimeout: 120, retentionDays: 90 }
    prod: { workerType: G.2X, numberOfWorkers: 10, jobTimeout: 180, retentionDays: 365 }
```

---

## E7: DataLakeConfig

**Purpose**: Data lake architecture configuration.

```yaml
DataLakeConfig:
  properties:
    architecture: string    # "medallion" (default)
    layers: DataLakeLayer[]
  constraints:
    - At least 1 layer required
    - Layer names must be unique
```

---

## E8: DataLakeLayer

**Purpose**: Individual data lake layer definition.

```yaml
DataLakeLayer:
  properties:
    name: string            # bronze, silver, gold (or custom)
    purpose: string         # Human-readable description
    format: string          # parquet, json, csv, avro
    schemaEnforcement: string # "read" (bronze) or "write" (silver, gold)
    partitionStrategy: string # "ingestion-date" or "business-key"
    retentionDays: number   # Layer-specific retention
  defaults:
    bronze: { format: source, schemaEnforcement: read, partitionStrategy: ingestion-date, retentionDays: 90 }
    silver: { format: parquet, schemaEnforcement: write, partitionStrategy: business-key, retentionDays: 365 }
    gold: { format: parquet, schemaEnforcement: write, partitionStrategy: business-key, retentionDays: 730 }
```

---

## E9: TaggingConfig

**Purpose**: Enterprise tagging standards with customization.

```yaml
TaggingConfig:
  properties:
    required: TagDefinition[]   # Must be present on all resources
    optional: TagDefinition[]   # Applied when value provided
    custom: TagDefinition[]     # Team-specific additions
  constraints:
    - Required tags must have non-empty values
    - Tag keys must be valid AWS tag keys (1-128 chars, no aws: prefix)
    - Tag values must be valid (0-256 chars)
```

---

## E10: TagDefinition

**Purpose**: Individual tag specification.

```yaml
TagDefinition:
  properties:
    key: string             # Tag key (e.g., "Environment")
    value: string           # Tag value or pattern (e.g., "{env}")
    description: string     # What this tag represents
    validation: string?     # Regex or enum for valid values
    source: string          # Where value comes from (config, derived, user-input)
  enterprise_defaults:
    - { key: Environment, value: "{env}", source: derived }
    - { key: Project, value: "{project.name}", source: config }
    - { key: Owner, value: "{project.owner}", source: config }
    - { key: CostCenter, value: "", source: user-input, validation: "^[A-Z]{2}-\\d{4}$" }
    - { key: DataClassification, value: "", source: user-input, validation: "public|internal|confidential|restricted" }
    - { key: Compliance, value: "", source: user-input }
    - { key: Team, value: "{project.team}", source: config }
    - { key: Pipeline, value: "{pipeline}", source: derived }
    - { key: RetentionPolicy, value: "", source: user-input, validation: "30d|90d|1y|3y|7y|permanent" }
```

---

## E11: ObservabilityConfig

**Purpose**: Logging and metrics configuration.

```yaml
ObservabilityConfig:
  properties:
    logging: LoggingConfig
    metrics: MetricsConfig
```

---

## E12: LoggingConfig

**Purpose**: Structured logging specification.

```yaml
LoggingConfig:
  properties:
    format: string          # "json" (only supported format in MVP)
    mandatoryFields: string[] # [timestamp, correlation_id, job_name, level, message]
    optionalFields: string[] # [records_processed, duration_ms, error_type, stage, source, target]
    level: string           # default log level: INFO
    sensitivePatterns: string[] # patterns to redact: [password, secret, token, api_key]
```

---

## E13: MetricsConfig

**Purpose**: CloudWatch custom metrics specification.

```yaml
MetricsConfig:
  properties:
    enabled: boolean        # default: true
    namespace: string       # default: "{project}/GlueJobs"
    metrics: MetricDefinition[]
  default_metrics:
    - { name: RecordsProcessed, unit: Count, emitOn: job-completion }
    - { name: JobDuration, unit: Seconds, emitOn: job-completion }
    - { name: ErrorCount, unit: Count, emitOn: error }
    - { name: DataQualityScore, unit: Percent, emitOn: dq-check-completion }
```

---

## E14: GlueJobDefinition

**Purpose**: Represents a single Glue job to be generated.

```yaml
GlueJobDefinition:
  properties:
    name: string            # Resolved from naming pattern
    type: string            # "pyspark" | "python-shell"
    description: string
    scriptPath: string      # S3 path to job script
    arguments: JobArgument[]
    bookmarkEnabled: boolean
    connections: string[]   # Glue connection names
    securityConfiguration: string
    workerConfig: WorkerConfig (from environment settings)
    tags: Record<string, string> (resolved from TaggingConfig)
```

---

## E15: GlueCatalogTable

**Purpose**: Represents a Data Catalog table definition.

```yaml
GlueCatalogTable:
  properties:
    databaseName: string
    tableName: string
    description: string
    columns: ColumnDefinition[]
    partitionKeys: ColumnDefinition[]
    storageFormat: string   # parquet, json, csv, avro
    location: string        # S3 path (resolved from naming)
    serdeInfo: SerDeConfig
    schemaVersion: number   # For schema evolution tracking
```

---

## E16: ColumnDefinition

**Purpose**: Table column specification.

```yaml
ColumnDefinition:
  properties:
    name: string            # Column name (snake_case)
    type: string            # Glue/Hive type (string, int, bigint, double, timestamp, etc.)
    description: string     # Column description
    nullable: boolean       # Whether null is allowed
    comment: string?        # Additional metadata
```

---

## Entity Relationship Diagram

```
ProjectConfiguration (root)
├── ProjectMetadata
├── NamingConventions
├── ServiceSelection
├── Environment[] ──── EnvironmentSettings
├── DataLakeConfig ──── DataLakeLayer[]
├── TaggingConfig ──── TagDefinition[]
└── ObservabilityConfig
    ├── LoggingConfig
    └── MetricsConfig

GlueJobDefinition (generated from config + user input)
├── references: NamingConventions (for name resolution)
├── references: EnvironmentSettings (for worker config)
├── references: TaggingConfig (for tags)
└── references: ObservabilityConfig (for logging/metrics)

GlueCatalogTable (generated from config + user input)
├── references: NamingConventions (for location)
├── references: DataLakeLayer (for storage format)
└── contains: ColumnDefinition[]
```
