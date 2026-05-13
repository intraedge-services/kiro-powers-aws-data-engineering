# Code Generation Plan — Unit 1: MVP

## Unit Context
- **Unit**: Unit 1 — MVP (Core + Glue Experience)
- **Stories**: US-01, US-02, US-04, US-05, US-06, US-09, US-10, US-14, US-16, US-21, US-22
- **Project Type**: Greenfield (Kiro Power package)
- **Code Location**: Workspace root (`kiro-powers-aws-data-engineering/`)

## Generation Approach
- **Structure**: Kiro Power package (package.json, POWER.md, mcp.json, steering/, templates/)
- **Languages**: Markdown (steering/docs), Python (Glue templates), TypeScript (CDK templates), YAML (config)
- **No runtime code**: Power is static content consumed by Kiro IDE

---

## Code Generation Steps

### Step 1: Project Structure Setup
- [ ] Create `package.json` with Power metadata (name, version, description, keywords, mcpServers)
- [ ] Create `mcp.json` with awslabs/aws-data-engineering-mcp-server configuration
- [ ] Create root `README.md` with repository documentation
- [ ] **Stories**: US-01

### Step 2: POWER.md Documentation
- [ ] Create `POWER.md` with:
  - Power overview and capabilities
  - Quick start guide
  - Interactive wizard flow (simple mode: 4 questions)
  - Advanced options documentation
  - MCP tool workflows and usage examples
  - Configuration reference (data-eng-config.yaml schema)
  - Tagging standards reference
  - Troubleshooting guide
  - Architecture decision records (appendix)
  - Customization extension points (placeholder for Unit 3)
- [ ] **Stories**: US-01, US-02, US-04

### Step 3: Base Steering File
- [ ] Create `steering/base-standards.md` with front-matter (`inclusion: always`)
- [ ] Include rules for:
  - Naming conventions (configurable patterns)
  - Enterprise tagging enforcement
  - Structured JSON logging (mandatory fields)
  - Error handling patterns (full resilience)
  - Secrets management (no hardcoded credentials)
  - Dependency pinning
  - Code documentation standards
- [ ] **Stories**: US-01, US-14

### Step 4: Glue Patterns Steering File
- [ ] Create `steering/glue-patterns.md` with front-matter (`inclusion: fileMatch`, patterns: `**/glue/**`, `**/*_job.py`, `**/*_etl.py`)
- [ ] Include rules for:
  - PySpark job structure (lifecycle pattern)
  - Performance optimization (pushdown, partition pruning, broadcast)
  - Bookmark management (smart defaults)
  - Argument parsing (hybrid pattern)
  - Data quality checks
  - Schema evolution handling
  - DPU sizing guidance
- [ ] **Stories**: US-05, US-06, US-22

### Step 5: CDK Patterns Steering File
- [ ] Create `steering/cdk-patterns.md` with front-matter (`inclusion: fileMatch`, patterns: `**/cdk/**`, `**/infra/**`, `**/*-stack.ts`, `**/*.construct.ts`)
- [ ] Include rules for:
  - L2 + custom L3 construct usage
  - Encryption at rest/transit (SECURITY-01)
  - IAM least-privilege (SECURITY-06)
  - Tagging via CDK Aspect
  - Multi-environment configuration
  - Stack naming conventions
  - Security configuration for Glue
- [ ] **Stories**: US-09, US-10, US-14

### Step 6: PySpark Job Reference Template
- [ ] Create `templates/reference/glue/pyspark-job/README.md`
- [ ] Create `templates/reference/glue/pyspark-job/src/main_job.py` — Complete PySpark job with:
  - Argument parsing (hybrid: getResolvedOptions + S3 config)
  - Structured logger initialization
  - GlueContext setup with SparkConf
  - Bookmark management (smart defaults)
  - Source read with pushdown predicates
  - Schema validation
  - Transformation placeholder
  - Data quality checks
  - Target write with partitioning
  - Metrics emission
  - Full resilience error handling
- [ ] Create `templates/reference/glue/pyspark-job/src/transformations.py` — Transformation module placeholder
- [ ] Create `templates/reference/glue/pyspark-job/tests/test_main_job.py` — Unit test with mocked SparkSession
- [ ] Create `templates/reference/glue/pyspark-job/tests/conftest.py` — pytest fixtures (SparkSession, sample data)
- [ ] Create `templates/reference/glue/pyspark-job/requirements.txt` — Pinned dependencies
- [ ] Create `templates/reference/glue/pyspark-job/pyproject.toml` — Project config (ruff, mypy, pytest)
- [ ] **Stories**: US-05, US-16

### Step 7: Python Shell Job Reference Template
- [ ] Create `templates/reference/glue/python-shell-job/README.md`
- [ ] Create `templates/reference/glue/python-shell-job/src/main_job.py` — Complete Python Shell job with:
  - Argument parsing
  - Structured logger
  - boto3 session management
  - Secrets Manager integration
  - Retry logic for external calls
  - Error handling
  - Metrics emission
- [ ] Create `templates/reference/glue/python-shell-job/tests/test_main_job.py` — Unit test
- [ ] Create `templates/reference/glue/python-shell-job/requirements.txt`
- [ ] **Stories**: US-06, US-16

### Step 8: CDK Glue Stack Reference Template
- [ ] Create `templates/reference/cdk/glue-stack/README.md`
- [ ] Create `templates/reference/cdk/glue-stack/lib/glue-job-construct.ts` — L3 GlueJob construct
- [ ] Create `templates/reference/cdk/glue-stack/lib/tagging-aspect.ts` — Enterprise tagging CDK Aspect
- [ ] Create `templates/reference/cdk/glue-stack/lib/glue-stack.ts` — Main stack composing constructs
- [ ] Create `templates/reference/cdk/glue-stack/bin/app.ts` — CDK app entry point
- [ ] Create `templates/reference/cdk/glue-stack/package.json` — CDK dependencies (pinned)
- [ ] Create `templates/reference/cdk/glue-stack/tsconfig.json` — TypeScript config
- [ ] Create `templates/reference/cdk/glue-stack/cdk.json` — CDK config with context
- [ ] Create `templates/reference/cdk/glue-stack/test/glue-stack.test.ts` — CDK assertion tests
- [ ] **Stories**: US-09, US-14

### Step 9: CDK S3 Data Lake Reference Template
- [ ] Create `templates/reference/cdk/s3-datalake/README.md`
- [ ] Create `templates/reference/cdk/s3-datalake/lib/data-lake-construct.ts` — L3 DataLake construct (bronze/silver/gold)
- [ ] Create `templates/reference/cdk/s3-datalake/lib/datalake-stack.ts` — Stack using DataLake construct
- [ ] Create `templates/reference/cdk/s3-datalake/test/datalake-stack.test.ts` — CDK tests
- [ ] **Stories**: US-10

### Step 10: CDK Glue Catalog Reference Template
- [ ] Create `templates/reference/cdk/catalog/README.md`
- [ ] Create `templates/reference/cdk/catalog/lib/catalog-construct.ts` — Database + Table constructs
- [ ] Create `templates/reference/cdk/catalog/lib/catalog-stack.ts` — Stack using Catalog construct
- [ ] Create `templates/reference/cdk/catalog/test/catalog-stack.test.ts` — CDK tests
- [ ] **Stories**: US-21

### Step 11: Core Snippets — Logging
- [ ] Create `templates/snippets/logging/README.md`
- [ ] Create `templates/snippets/logging/structured_logger.py` — StructuredLogger class (LC-01)
- [ ] Create `templates/snippets/logging/test_structured_logger.py` — Unit tests
- [ ] **Stories**: US-05, US-06

### Step 12: Core Snippets — Error Handling
- [ ] Create `templates/snippets/error-handling/README.md`
- [ ] Create `templates/snippets/error-handling/base_error_handler.py` — BaseErrorHandler + ErrorCategory (LC-02)
- [ ] Create `templates/snippets/error-handling/retry_handler.py` — RetryHandler with exponential backoff
- [ ] Create `templates/snippets/error-handling/circuit_breaker.py` — CircuitBreaker (critical jobs)
- [ ] Create `templates/snippets/error-handling/dead_letter_handler.py` — DeadLetterHandler (critical jobs)
- [ ] Create `templates/snippets/error-handling/test_error_handling.py` — Unit tests
- [ ] **Stories**: US-05, US-06

### Step 13: Core Snippets — Configuration
- [ ] Create `templates/snippets/config/README.md`
- [ ] Create `templates/snippets/config/config_loader.py` — ConfigLoader class (LC-04)
- [ ] Create `templates/snippets/config/argument_parser.py` — Glue argument parsing utility
- [ ] Create `templates/snippets/config/test_config_loader.py` — Unit tests
- [ ] **Stories**: US-05, US-06

### Step 14: Core Snippets — Data Quality
- [ ] Create `templates/snippets/data-quality/README.md`
- [ ] Create `templates/snippets/data-quality/dq_checker.py` — DataQualityChecker class (LC-05)
- [ ] Create `templates/snippets/data-quality/test_dq_checker.py` — Unit tests
- [ ] **Stories**: US-05, US-22

### Step 15: Core Snippets — Observability
- [ ] Create `templates/snippets/observability/README.md`
- [ ] Create `templates/snippets/observability/metrics_emitter.py` — MetricsEmitter class (LC-03)
- [ ] Create `templates/snippets/observability/test_metrics_emitter.py` — Unit tests
- [ ] **Stories**: US-05, US-06

### Step 16: Security Snippets
- [ ] Create `templates/snippets/security/README.md`
- [ ] Create `templates/snippets/security/data_masker.py` — DataMasker class (LC-06)
- [ ] Create `templates/snippets/security/audit_logger.py` — AuditLogger class (LC-07)
- [ ] Create `templates/snippets/security/test_security.py` — Unit tests
- [ ] **Stories**: US-05

### Step 17: Configuration Templates
- [ ] Create `templates/config/data-eng-config.template.yaml` — Full config schema with defaults and comments
- [ ] Create `templates/config/tagging-defaults.yaml` — Enterprise tag definitions
- [ ] Create `templates/config/environments.yaml` — Environment configuration template (dev/staging/prod)
- [ ] **Stories**: US-02, US-04, US-14

### Step 18: CDK Observability Construct
- [ ] Create `templates/reference/cdk/glue-stack/lib/observability-construct.ts` — Dashboard + alarms (LC-11)
- [ ] **Stories**: US-09

### Step 19: Documentation Summary
- [ ] Create `aidlc-docs/construction/unit1-mvp/code/code-generation-summary.md` — Summary of all generated files
- [ ] **Stories**: All Unit 1 stories

---

## Story Traceability

| Story | Steps Implementing |
|---|---|
| US-01 | Steps 1, 2, 3 |
| US-02 | Steps 2, 17 |
| US-04 | Steps 2, 17 |
| US-05 | Steps 4, 6, 11, 12, 13, 14, 15, 16 |
| US-06 | Steps 4, 7, 11, 12, 13, 15 |
| US-09 | Steps 5, 8, 18 |
| US-10 | Steps 5, 9 |
| US-14 | Steps 3, 5, 8, 17 |
| US-16 | Steps 6, 7 |
| US-21 | Steps 10 |
| US-22 | Steps 4, 14 |

---

## Total Scope
- **19 steps** covering all Unit 1 MVP deliverables
- **~55 files** to generate across steering, templates, snippets, and config
- **All 11 stories** covered with full traceability
