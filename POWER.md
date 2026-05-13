# AWS Data Engineering Power

## Overview

This Power accelerates AWS data engineering development by providing production-ready templates, intelligent steering, and access to AWS data engineering MCP tools. It generates Glue jobs, CDK infrastructure, testing patterns, and CI/CD pipelines following enterprise best practices.

## Capabilities

- **Project Scaffolding** — Interactive wizard creates complete project structure
- **Code Generation Guidance** — Steering files ensure all generated code follows best practices
- **AWS MCP Tools** — Direct access to AWS data engineering operations
- **Enterprise Standards** — Tagging, naming, security, and observability baked in
- **Modular Architecture** — Pick only the components you need

## Quick Start

Ask me to create a new data engineering project and I'll guide you through setup:

```
"Create a new data engineering project for customer analytics"
```

I'll ask a few questions, then scaffold a complete project with:
- PySpark Glue jobs with logging, error handling, and performance optimization
- CDK infrastructure with encryption, least-privilege IAM, and tagging
- Unit tests with mocked Spark contexts
- Configuration for dev/staging/prod environments

---

## Interactive Setup Wizard

### Simple Mode (Default)

When you request a new project, I'll ask these essential questions:

1. **Project name** — What should this project be called? (kebab-case)
2. **Pipeline type** — What kind of pipeline? (batch-etl / data-quality / aggregation)
3. **Primary data source** — Where does data come from? (s3 / rds / api / kinesis)
4. **Target destination** — Where does data go? (s3-datalake / redshift / athena-table)

Smart defaults are applied for everything else. You'll get a working project in seconds.

### Advanced Options

Say "I want advanced options" or "show me more configuration" to access:

5. **AWS services** — Select specific services (Glue, Step Functions, S3, Athena, Redshift, Lake Formation, EventBridge)
6. **Environments** — Configure environment names and settings
7. **Tagging** — Customize enterprise tags beyond defaults
8. **Testing level** — Choose test types (unit / integration / data quality)
9. **Observability** — Configure metrics and dashboards
10. **Job criticality** — Set reliability level (critical / standard / low)

---

## Configuration Reference

After scaffolding, your project contains `data-eng-config.yaml`:

```yaml
project:
  name: my-analytics-pipeline
  description: Customer analytics ETL pipeline
  owner: team@company.com
  team: data-engineering

naming:
  jobPattern: "{project}-{pipeline}-{job}"
  s3PathPattern: "s3://{bucket}/{layer}/{domain}/{table}/"
  stackPattern: "{project}-{env}-{component}"

services:
  glue: true
  s3DataLake: true
  glueCatalog: true

environments:
  - name: dev
    region: us-east-1
    settings:
      workerType: G.1X
      numberOfWorkers: 2
      jobTimeout: 60
      retentionDays: 30
  - name: staging
    region: us-east-1
    settings:
      workerType: G.1X
      numberOfWorkers: 5
      jobTimeout: 120
      retentionDays: 90
  - name: prod
    region: us-east-1
    settings:
      workerType: G.2X
      numberOfWorkers: 10
      jobTimeout: 180
      retentionDays: 365

dataLake:
  architecture: medallion
  layers:
    - name: bronze
      purpose: Raw source data, original format
      format: source
      partitionStrategy: ingestion-date
    - name: silver
      purpose: Cleaned, typed, deduplicated
      format: parquet
      partitionStrategy: business-key
    - name: gold
      purpose: Business-ready aggregates and models
      format: parquet
      partitionStrategy: business-key

tagging:
  required:
    - key: Environment
      value: "{env}"
      source: derived
    - key: Project
      value: "{project.name}"
      source: config
    - key: Owner
      value: "{project.owner}"
      source: config
    - key: CostCenter
      source: user-input
    - key: DataClassification
      validation: "public|internal|confidential|restricted"
      source: user-input
    - key: Team
      value: "{project.team}"
      source: config
    - key: Pipeline
      value: "{pipeline}"
      source: derived
    - key: RetentionPolicy
      validation: "30d|90d|1y|3y|7y|permanent"
      source: user-input

observability:
  logging:
    format: json
    mandatoryFields: [timestamp, correlation_id, job_name, level, message]
  metrics:
    enabled: true
    namespace: "{project}/GlueJobs"
```

---

## MCP Tool Workflows

This Power provides access to the AWS Data Engineering MCP server. Common workflows:

### Create a Glue Job
```
"Create a PySpark Glue job that reads from the orders table and writes to the silver layer"
```

### Query the Data Catalog
```
"Show me the schema for the customers table in the analytics database"
```

### Check Job Status
```
"What's the status of the last run of the customer-etl job?"
```

### Manage Crawlers
```
"Create a crawler for the new sales data in s3://datalake/bronze/sales/"
```

---

## Steering Files

This Power includes steering files that automatically guide code generation:

| File | Activation | Purpose |
|---|---|---|
| `base-standards.md` | Always active | Naming, tagging, logging, security, error handling |
| `glue-patterns.md` | When working on `**/glue/**` or `**/*_job.py` | PySpark patterns, performance, bookmarks |
| `cdk-patterns.md` | When working on `**/cdk/**` or `**/*-stack.ts` | CDK constructs, IAM, encryption |

---

## Templates

### Reference Implementations (complete working examples)
- `templates/reference/glue/pyspark-job/` — Production-ready PySpark job
- `templates/reference/glue/python-shell-job/` — Lightweight Python Shell job
- `templates/reference/cdk/glue-stack/` — CDK stack for Glue resources
- `templates/reference/cdk/s3-datalake/` — S3 data lake (bronze/silver/gold)
- `templates/reference/cdk/catalog/` — Glue Data Catalog definitions

### Snippets (reusable code blocks)
- `templates/snippets/logging/` — Structured JSON logging
- `templates/snippets/error-handling/` — Full resilience error handling
- `templates/snippets/config/` — Configuration loading
- `templates/snippets/data-quality/` — Data quality checks
- `templates/snippets/observability/` — CloudWatch metrics
- `templates/snippets/security/` — Data masking, audit logging

---

## Tagging Standards

All generated resources are tagged with enterprise defaults:

| Tag | Description | Source |
|---|---|---|
| Environment | Deployment environment (dev/staging/prod) | Auto-derived |
| Project | Project name | Config |
| Owner | Team/individual owner | Config |
| CostCenter | Cost allocation code | User-provided |
| DataClassification | Data sensitivity level | User-provided |
| Compliance | Compliance framework | User-provided |
| Team | Owning team | Config |
| Pipeline | Pipeline identifier | Auto-derived |
| RetentionPolicy | Data retention period | User-provided |

Custom tags can be added via `tagging.custom` in config.

---

## Troubleshooting

### Power won't activate
- Ensure `uvx` is installed (`pip install uv` or `brew install uv`)
- Check that the MCP server starts: `uvx awslabs.aws-data-engineering-mcp-server@latest`
- Verify AWS credentials are configured

### Generated code has errors
- Check `data-eng-config.yaml` for valid values
- Ensure all required tags have values
- Verify environment names are lowercase alphanumeric

### CDK deployment fails
- Run `cdk synth` first to check for errors
- Verify AWS account/region in CDK context
- Check IAM permissions for deployment

---

## Architecture Decisions

### ADR-01: Medallion Architecture for Data Lake
**Decision**: Use bronze/silver/gold naming (medallion) for data lake layers.
**Rationale**: Industry standard, clear transformation semantics, widely understood.

### ADR-02: Custom Data Quality (No External Framework)
**Decision**: Use lightweight custom DQ utilities instead of Great Expectations.
**Rationale**: Avoids heavy dependencies in Glue jobs, simpler packaging, sufficient for common checks.

### ADR-03: Hybrid Argument Pattern
**Decision**: Essential args via getResolvedOptions + extended config from S3.
**Rationale**: Simple jobs stay simple, complex jobs get full configuration without argument explosion.

### ADR-04: Configurable Naming Conventions
**Decision**: All naming patterns are configurable in data-eng-config.yaml.
**Rationale**: Different teams have different conventions; Power provides defaults but doesn't force them.

### ADR-05: Layered Steering Files
**Decision**: Base steering (always active) + domain overlays (context-activated).
**Rationale**: Minimal context usage when not needed, full guidance when relevant.
