# Code Generation Plan — Unit 2: Standard

## Unit Context
- **Unit**: Unit 2 — Standard (Testing + Orchestration + CI/CD)
- **Stories**: US-07, US-08, US-11, US-12, US-13, US-17, US-18, US-19, US-20, US-27, US-29
- **Dependencies**: Unit 1 (MVP) must be complete
- **Additions to**: Existing Power package structure

---

## Code Generation Steps

### Step 1: Testing Steering File
- [ ] Create `steering/testing-patterns.md` (fileMatch: `**/tests/**`)
- [ ] **Stories**: US-17, US-18

### Step 2: CI/CD Steering File
- [ ] Create `steering/cicd-patterns.md` (fileMatch: `**/.github/**`, `**/pipeline/**`)
- [ ] **Stories**: US-19, US-20

### Step 3: Step Functions CDK Template
- [ ] Create `templates/reference/cdk/step-functions/README.md`
- [ ] Create `templates/reference/cdk/step-functions/lib/pipeline-construct.ts`
- [ ] Create `templates/reference/cdk/step-functions/lib/step-functions-stack.ts`
- [ ] Create `templates/reference/cdk/step-functions/test/step-functions-stack.test.ts`
- [ ] **Stories**: US-11

### Step 4: EventBridge CDK Template
- [ ] Create `templates/reference/cdk/eventbridge/README.md`
- [ ] Create `templates/reference/cdk/eventbridge/lib/schedule-construct.ts`
- [ ] Create `templates/reference/cdk/eventbridge/lib/eventbridge-stack.ts`
- [ ] Create `templates/reference/cdk/eventbridge/test/eventbridge-stack.test.ts`
- [ ] **Stories**: US-12

### Step 5: Integration Test Template
- [ ] Create `templates/reference/testing/integration/README.md`
- [ ] Create `templates/reference/testing/integration/docker-compose.test.yml`
- [ ] Create `templates/reference/testing/integration/conftest.py`
- [ ] Create `templates/reference/testing/integration/test_pipeline_e2e.py`
- [ ] **Stories**: US-17

### Step 6: Data Quality Test Template
- [ ] Create `templates/reference/testing/data-quality/README.md`
- [ ] Create `templates/reference/testing/data-quality/dq_config.yaml`
- [ ] Create `templates/reference/testing/data-quality/test_data_quality.py`
- [ ] Create `templates/reference/testing/data-quality/conftest.py`
- [ ] **Stories**: US-18

### Step 7: Unit Test Enhancements
- [ ] Create `templates/reference/testing/unit-tests/README.md`
- [ ] Create `templates/reference/testing/unit-tests/conftest.py` (enhanced fixtures)
- [ ] **Stories**: US-17

### Step 8: GitHub Actions CI/CD Template
- [ ] Create `templates/reference/cicd/github-actions/README.md`
- [ ] Create `templates/reference/cicd/github-actions/.github/workflows/ci.yml`
- [ ] Create `templates/reference/cicd/github-actions/.github/workflows/deploy.yml`
- [ ] Create `templates/reference/cicd/github-actions/.github/PULL_REQUEST_TEMPLATE.md`
- [ ] **Stories**: US-19, US-29

### Step 9: CodePipeline Alternative Template
- [ ] Create `templates/reference/cicd/codepipeline/README.md`
- [ ] Create `templates/reference/cicd/codepipeline/lib/pipeline-stack.ts`
- [ ] **Stories**: US-19

### Step 10: Build Configuration Template
- [ ] Create `templates/reference/cicd/build/Makefile`
- [ ] Create `templates/reference/cicd/build/scripts/package-glue-job.sh`
- [ ] Create `templates/reference/cicd/build/.pre-commit-config.yaml`
- [ ] **Stories**: US-20, US-29

### Step 11: Data Quality Snippets
- [ ] Create `templates/snippets/data-quality/dq_checker.py` (enhanced from Unit 1)
- [ ] Create `templates/snippets/data-quality/dq_config_loader.py`
- [ ] Create `templates/snippets/data-quality/test_dq_checker.py`
- [ ] **Stories**: US-07, US-18

### Step 12: Observability Snippets
- [ ] Create `templates/snippets/observability/README.md`
- [ ] Create `templates/snippets/observability/dashboard_config.py`
- [ ] Create `templates/snippets/observability/alarm_config.py`
- [ ] **Stories**: US-08

### Step 13: Multi-Environment CDK Enhancement
- [ ] Create `templates/reference/cdk/glue-stack/lib/multi-env-config.ts`
- [ ] **Stories**: US-13

### Step 14: Pipeline Integration Patterns
- [ ] Create `templates/snippets/integration/README.md`
- [ ] Create `templates/snippets/integration/upstream_connector.py`
- [ ] **Stories**: US-27

### Step 15: Update POWER.md
- [ ] Update `POWER.md` with advanced wizard questions for testing, CI/CD, orchestration
- [ ] **Stories**: US-07, US-08, US-11, US-12, US-19

### Step 16: Update Configuration Template
- [ ] Update `templates/config/data-eng-config.template.yaml` with pipelines, testing, cicd sections
- [ ] **Stories**: US-11, US-12, US-13, US-19
