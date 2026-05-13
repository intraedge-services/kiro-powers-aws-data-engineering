# Business Logic Model — Unit 2: Standard

## 1. Step Functions Orchestration Logic

### Configurable State Machine Patterns

Users define pipeline orchestration in `data-eng-config.yaml`:

```yaml
pipelines:
  customer-analytics:
    pattern: sequential          # sequential | parallel | dag
    jobs:
      - name: extract-customers
        type: pyspark
        dependsOn: []
      - name: extract-orders
        type: pyspark
        dependsOn: []
      - name: join-customer-orders
        type: pyspark
        dependsOn: [extract-customers, extract-orders]
      - name: aggregate-metrics
        type: pyspark
        dependsOn: [join-customer-orders]
    errorHandling:
      retryAttempts: 2
      backoffRate: 2.0
      notifyOnFailure: true
    schedule:
      type: cron
      expression: "cron(0 6 * * ? *)"  # Daily at 6 AM UTC
```

### Pattern Resolution
| Pattern | Behavior |
|---|---|
| sequential | Jobs execute in order listed, each waits for previous |
| parallel | Jobs without dependencies run simultaneously, join at dependents |
| dag | Full dependency graph resolution, maximum parallelism |

### State Machine Generation
```
START → Parse dependencies → Generate ASL definition → Create CDK construct
  - Sequential: Chain states linearly
  - Parallel: Use Parallel state for independent jobs, then join
  - DAG: Topological sort, group into parallel waves
```

### Error Handling in State Machine
- Each job state: retry with exponential backoff (configurable attempts)
- Catch block: route to failure notification state
- Failure state: publish to SNS topic + emit failure metric

---

## 2. EventBridge Scheduling Logic

### Schedule Configuration
```yaml
schedule:
  type: cron | rate
  expression: "cron(0 6 * * ? *)"    # or "rate(1 hour)"
  enabled: true
  timezone: UTC                        # Optional timezone
```

### Schedule → Target Mapping
- Schedule triggers Step Functions execution (if orchestrated pipeline)
- Schedule triggers Glue job directly (if single job)
- EventBridge rule includes: input payload with environment, correlation_id

---

## 3. Integration Test Infrastructure

### Docker Compose Setup (Primary)
```yaml
# docker-compose.test.yml
services:
  glue:
    image: amazon/aws-glue-libs:glue_libs_4.0.0_image_01
    volumes:
      - ./src:/home/glue_user/workspace/src
      - ./tests:/home/glue_user/workspace/tests
    environment:
      - AWS_DEFAULT_REGION=us-east-1
      - DISABLE_SSL=true
    command: pytest tests/integration/ -v

  localstack:  # Optional: full AWS simulation
    image: localstack/localstack:3.0
    ports:
      - "4566:4566"
    environment:
      - SERVICES=s3,glue,secretsmanager
```

### Integration Test Structure
```python
# tests/integration/test_pipeline_e2e.py
@pytest.mark.integration
class TestPipelineEndToEnd:
    def test_reads_from_source_and_writes_to_target(self, spark, s3_client):
        """Full pipeline execution with real Spark context."""
        # Setup: create source data in local S3 (or mocked)
        # Execute: run main_job with test arguments
        # Assert: verify output data in target location
        # Cleanup: remove test data
```

---

## 4. Data Quality Test Logic

### Inline Checks (during job execution)
Already defined in Unit 1 (DQChecker in job code). Unit 2 extends with:
- Configurable check definitions per table/pipeline
- Threshold-based pass/fail
- Metrics emission for each check

### Separate Validation Suite (post-job)
```python
# tests/data-quality/test_silver_layer_quality.py
@pytest.mark.dq
class TestSilverLayerQuality:
    """Run after ETL job completes to validate output quality."""
    
    def test_no_nulls_in_required_fields(self, target_df):
        """Verify required fields have no null values."""
        
    def test_unique_keys(self, target_df):
        """Verify primary key uniqueness."""
        
    def test_referential_integrity(self, target_df, reference_df):
        """Verify foreign key references exist."""
        
    def test_value_ranges(self, target_df):
        """Verify values are within expected business ranges."""
        
    def test_freshness(self, target_df):
        """Verify data is not stale (max age check)."""
```

### DQ Configuration
```yaml
# data-quality-config.yaml
tables:
  silver_orders:
    checks:
      - type: not_null
        columns: [order_id, customer_id, amount, created_at]
      - type: unique
        columns: [order_id]
      - type: range
        column: amount
        min: 0
        max: 1000000
      - type: freshness
        column: created_at
        maxAgeDays: 2
    threshold: 0.99  # 99% must pass
```

---

## 5. CI/CD Pipeline Logic

### GitHub Actions (Primary)
```
Trigger: push to main/feature branches

Stages:
1. BUILD
   - Install dependencies
   - Lint (ruff) + type check (mypy) + format check (black)
   - Package Glue job artifacts (zip/wheel)
   - CDK synth (validate infrastructure)

2. TEST
   - Run unit tests (pytest -m unit)
   - Run integration tests (docker-compose up + pytest -m integration)
   - Run data quality tests (pytest -m dq) [if test data available]
   - Generate coverage report

3. DEPLOY-DEV (automatic)
   - CDK deploy to dev environment
   - Upload Glue scripts to S3
   - Run smoke test (trigger job, verify success)

4. DEPLOY-STAGING (automatic after dev succeeds)
   - CDK deploy to staging
   - Upload Glue scripts
   - Run integration tests against staging
   - Run data quality validation

5. DEPLOY-PROD (manual approval required)
   - Wait for manual approval (GitHub environment protection)
   - CDK deploy to prod
   - Upload Glue scripts
   - Run smoke test
   - Notify team of deployment
```

### CodePipeline (Alternative)
Same stages but using:
- CodeBuild for build/test
- CodePipeline for orchestration
- Manual approval action for prod gate
- S3 for artifact storage

### Multi-Environment Deployment
- Each environment has its own CDK context values
- Environment-specific settings from `data-eng-config.yaml`
- Stack names include environment: `{project}-{env}-{component}`
- Separate AWS accounts per environment (optional, configurable)

---

## 6. Build and Package Logic

### Python Package Structure
```
dist/
├── {job-name}.zip          # Glue job script + dependencies
├── common-libs.zip         # Shared utilities (logging, error handling, etc.)
└── requirements.txt        # For reference
```

### Build Steps
1. Install dependencies into `dist/` directory
2. Package job script + dependencies into zip
3. Package shared libraries separately (reused across jobs)
4. Upload to S3 deployment bucket: `s3://{project}-{env}-artifacts/glue-scripts/`

---

## 7. Git Integration Patterns

### Branch Strategy
- `main` — production-ready code
- `develop` — integration branch
- `feature/*` — feature branches
- CI runs on all branches, CD only on main

### Generated Git Artifacts
- `.gitignore` — Python, CDK, Glue-specific ignores
- `.pre-commit-config.yaml` — ruff, black, mypy on commit
- `PULL_REQUEST_TEMPLATE.md` — Data pipeline PR checklist
