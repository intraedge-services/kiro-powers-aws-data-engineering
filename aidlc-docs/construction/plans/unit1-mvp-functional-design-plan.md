# Functional Design Plan — Unit 1: MVP

## Overview
Design the detailed business logic for the MVP unit: Power Core + Glue Experience. This covers the wizard flow logic, template content specifications, steering file rules, configuration schema, and tagging validation.

---

## Design Questions

Please answer the following questions by filling in the letter choice after the [Answer]: tag.

### Question 1: Glue Job Naming Convention
What naming convention should generated Glue jobs follow?

A) `{project}-{pipeline}-{job-name}` (e.g., `analytics-ingestion-raw-to-processed`)
B) `{team}-{env}-{job-name}` (e.g., `data-eng-dev-customer-etl`)
C) `{domain}-{layer}-{action}` (e.g., `sales-raw-extract`, `sales-processed-transform`)
D) Configurable — user defines pattern in data-eng-config.yaml, Power enforces it
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 2: S3 Path Convention for Data Lake
What S3 path structure should the data lake templates use?

A) `s3://{bucket}/{layer}/{domain}/{table}/` (e.g., `s3://datalake/raw/sales/orders/`)
B) `s3://{bucket}/{layer}/{source}/{table}/{partition}/` (e.g., `s3://datalake/raw/mysql/orders/year=2024/`)
C) `s3://{bucket}/{env}/{layer}/{domain}/{table}/` (e.g., `s3://datalake/prod/curated/sales/orders/`)
D) Configurable — user defines path pattern, Power enforces consistency
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 3: Glue Job Argument Pattern
How should Glue job arguments be structured in generated code?

A) Flat arguments — all args at top level via getResolvedOptions (e.g., `--source-database`, `--target-path`)
B) Grouped arguments — categorized into source, target, config groups
C) Config-driven — job reads a JSON/YAML config from S3 instead of individual arguments
D) Hybrid — essential args via getResolvedOptions + extended config from S3 for complex jobs
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 4: Error Handling Strategy in Glue Jobs
What error handling pattern should generated Glue jobs follow?

A) Simple try/except — catch all, log error, exit with failure code
B) Categorized exceptions — different handling for data errors vs. infrastructure errors vs. configuration errors
C) Retry with backoff — automatic retry for transient errors, immediate fail for permanent errors
D) Full resilience — categorized exceptions + retry for transient + dead letter queue for failed records + partial success support
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 5: Logging Format
What structured logging format should all generated jobs use?

A) JSON lines — one JSON object per log line (CloudWatch-friendly)
B) Key-value pairs — `timestamp=X level=Y correlation_id=Z message="..."` 
C) Python standard logging with JSON formatter
D) Custom format with mandatory fields (timestamp, correlation_id, job_name, level, message) — output as JSON
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 6: CDK Construct Level
What level of CDK constructs should generated infrastructure use?

A) L1 only (CfnGlueJob, CfnBucket) — maximum control, verbose
B) L2 preferred (glue.Job, s3.Bucket) — balanced abstraction
C) L3 / custom constructs — high-level patterns (e.g., DataLakeConstruct that creates all 3 layers)
D) L2 for standard resources + custom L3 constructs for complex patterns (data lake, pipeline)
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 7: Bookmark Management Pattern
How should Glue job bookmarks be handled in generated PySpark jobs?

A) Always enabled — every job uses bookmarks for incremental processing
B) Configurable per job — bookmark enabled/disabled via job argument
C) Pattern-based — bookmarks for source reads, disabled for full-refresh jobs, with clear documentation
D) Smart defaults — enabled for incremental jobs, disabled for full-refresh, with override capability
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 8: Data Lake Layer Definitions
How should the 3 data lake layers (raw/processed/curated) be defined?

A) Fixed definitions — raw=source format, processed=cleaned+typed, curated=business-ready aggregates
B) Configurable layers — user defines layer names and purposes in config
C) Standard 3 layers + optional staging layer between raw and processed
D) Medallion architecture naming — bronze/silver/gold with clear transformation rules per layer
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

## Execution Plan

- [x] Step 1: Define wizard flow logic (simple mode questions, defaults, validation)
- [x] Step 2: Define Glue job business logic patterns (PySpark + Python Shell)
- [x] Step 3: Define CDK infrastructure patterns (constructs, naming, security)
- [x] Step 4: Define configuration schema with validation rules
- [x] Step 5: Define tagging validation logic
- [x] Step 6: Define steering file rule specifications
- [x] Step 7: Generate business-logic-model.md
- [x] Step 8: Generate business-rules.md
- [x] Step 9: Generate domain-entities.md
