# Requirements Verification Questions

## Context
You want to create a **Kiro Power for AWS Data Engineering** that:
- Generates production-ready AWS Glue jobs with best practices
- Sets up proper project structure, tagging, and standards
- Wraps an existing AWS Data Engineering MCP server into a Power
- Provides reusable templates and scaffolding for data engineering teams

Please answer the following questions by filling in the letter choice after the [Answer]: tag.

---

## Question 1
What AWS data engineering services should this Power cover?

A) AWS Glue only (PySpark jobs, Python Shell jobs, crawlers, catalogs)
B) AWS Glue + Step Functions (orchestration of ETL pipelines)
C) Full data platform (Glue + Step Functions + S3 + Athena + Redshift + Lake Formation + EventBridge)
D) Full data platform + streaming (all of C plus Kinesis, MSK, Flink)
X) Other (please describe after [Answer]: tag below)

[Answer]: C

---

## Question 2
What Infrastructure as Code (IaC) approach should the Power generate?

A) AWS CDK (TypeScript)
B) AWS CDK (Python)
C) Terraform
D) CloudFormation (YAML/JSON)
E) Multiple options (user selects during generation)
X) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 3
What programming language should the generated Glue jobs use?

A) PySpark (Python with Spark) only
B) PySpark + Python Shell scripts
C) PySpark + Python Shell + Scala Spark
D) All supported Glue runtimes (PySpark, Python Shell, Scala, Ray)
X) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## Question 4
What project structure pattern should the Power scaffold?

A) Single Glue job with supporting infrastructure (simple)
B) Multi-job ETL pipeline with shared libraries (standard)
C) Full data platform monorepo with multiple pipelines, shared libs, and environments (enterprise)
D) Modular — user picks components to include during scaffolding
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

## Question 5
What tagging and governance standards should be enforced?

A) Basic AWS tagging (Environment, Project, Owner, CostCenter)
B) Enterprise tagging (Basic + DataClassification, Compliance, Team, Pipeline, RetentionPolicy)
C) Custom tagging strategy (team defines their own tags, Power provides the framework)
D) Both B and C — enterprise defaults with ability to customize
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

## Question 6
What best practices should the Power enforce in generated Glue jobs?

A) Code quality only (logging, error handling, type hints, docstrings)
B) Code quality + performance (partitioning, pushdown predicates, bookmark management, DPU optimization)
C) Code quality + performance + data quality (Great Expectations / Glue Data Quality rules, schema validation)
D) All of the above + observability (CloudWatch metrics, custom dashboards, alerting)
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

## Question 7
Should the Power include CI/CD pipeline templates?

A) No — just the application code and IaC
B) Yes — basic CI/CD (build, test, deploy to single environment)
C) Yes — multi-environment CI/CD (dev → staging → prod with approvals)
D) Yes — full GitOps with automated testing, quality gates, and rollback
X) Other (please describe after [Answer]: tag below)

[Answer]: C

---

## Question 8
What MCP server should this Power wrap?

A) awslabs/aws-data-engineering-mcp-server (official AWS Labs)
B) A custom MCP server we will build from scratch
C) Multiple MCP servers (data engineering + infrastructure)
D) I'm not sure — recommend the best option
X) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 9
What should happen when a user "activates" this Power?

A) Just provide documentation and tool access (lightweight)
B) Provide documentation + steering files that guide code generation standards
C) Full scaffolding — create project structure, config files, and starter templates automatically
D) Interactive setup wizard — ask user what they need, then scaffold accordingly
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

## Question 10
Who is the target audience for this Power?

A) Individual data engineers building Glue jobs
B) Data engineering teams following shared standards
C) Platform teams providing self-service data engineering capabilities
D) All of the above — adaptable to different team sizes and maturity levels
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

## Question 11
What testing patterns should be included in generated code?

A) Unit tests only (pytest with mocked Spark contexts)
B) Unit tests + integration tests (local Spark + Glue Docker containers)
C) Unit tests + integration tests + data quality tests
D) Full test pyramid (unit + integration + data quality + end-to-end pipeline tests)
X) Other (please describe after [Answer]: tag below)

[Answer]: C

---

## Question 12
Should the Power include data catalog and schema management patterns?

A) No — just job code and infrastructure
B) Yes — Glue Data Catalog table definitions and schema evolution patterns
C) Yes — full data mesh patterns (domains, data products, contracts)
D) Yes — Lake Formation permissions and fine-grained access control
X) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## Question: Security Extensions
Should security extension rules be enforced for this project?

A) Yes — enforce all SECURITY rules as blocking constraints (recommended for production-grade applications)
B) No — skip all SECURITY rules (suitable for PoCs, prototypes, and experimental projects)
X) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question: Property-Based Testing Extension
Should property-based testing (PBT) rules be enforced for this project?

A) Yes — enforce all PBT rules as blocking constraints (recommended for projects with business logic, data transformations, serialization, or stateful components)
B) Partial — enforce PBT rules only for pure functions and serialization round-trips (suitable for projects with limited algorithmic complexity)
C) No — skip all PBT rules (suitable for simple CRUD applications, UI-only projects, or thin integration layers with no significant business logic)
X) Other (please describe after [Answer]: tag below)

[Answer]: B
