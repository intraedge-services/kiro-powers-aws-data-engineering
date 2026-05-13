# Functional Design Plan — Unit 2: Standard

## Overview
Design the detailed business logic for Unit 2: Testing + Orchestration + CI/CD. This unit extends the MVP with Step Functions, EventBridge, integration testing, data quality testing, CI/CD pipelines, and observability patterns.

## Stories Covered
US-07, US-08, US-11, US-12, US-13, US-17, US-18, US-19, US-20, US-27, US-29

---

## Design Questions

Please answer the following questions by filling in the letter choice after the [Answer]: tag.

### Question 1: Step Functions State Machine Pattern
What pattern should the generated Step Functions orchestration follow?

A) Sequential — jobs run one after another in a fixed order
B) Parallel with join — independent jobs run in parallel, then merge
C) DAG-based — define dependencies, system determines execution order
D) Configurable — user defines the pattern per pipeline in config
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 2: CI/CD Pipeline Provider
Which CI/CD provider should be the primary template?

A) GitHub Actions only
B) AWS CodePipeline only
C) Both — user selects during wizard (default: GitHub Actions)
D) GitHub Actions primary + CodePipeline as alternative template
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 3: Integration Test Approach
How should integration tests run locally?

A) Docker Compose with aws-glue-libs image (full Spark context)
B) LocalStack for AWS service mocking + local Spark
C) Docker Compose with Glue libs + mocked AWS services (boto3 mocking)
D) Docker Compose with Glue libs primary + LocalStack optional for full AWS simulation
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 4: Data Quality Test Framework
How should data quality tests be structured?

A) Inline in job code — DQ checks run as part of the ETL job
B) Separate test suite — DQ tests run independently after job completion
C) Both — inline checks during job + separate validation suite for comprehensive testing
D) Configurable — user chooses inline vs. separate per pipeline
X) Other (please describe after [Answer]: tag below)

[Answer]: c

---

### Question 5: Deployment Approval Mechanism
How should the prod deployment approval gate work?

A) Manual approval in pipeline UI (GitHub Actions environment protection / CodePipeline manual approval)
B) Automated approval if all tests pass + manual for first deployment
C) Slack/Teams notification with approval button
D) Manual approval always required for prod, configurable for staging
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

## Execution Plan

- [ ] Step 1: Define Step Functions orchestration patterns
- [ ] Step 2: Define EventBridge scheduling patterns
- [ ] Step 3: Define integration test infrastructure
- [ ] Step 4: Define data quality test patterns
- [ ] Step 5: Define CI/CD pipeline logic (build → test → deploy)
- [ ] Step 6: Define multi-environment deployment patterns
- [ ] Step 7: Define observability extensions (anomaly detection, SLA)
- [ ] Step 8: Generate business-logic-model.md
- [ ] Step 9: Generate business-rules.md
- [ ] Step 10: Generate domain-entities.md
