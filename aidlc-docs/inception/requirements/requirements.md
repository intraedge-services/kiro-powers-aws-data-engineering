# Requirements Document: Kiro Power for AWS Data Engineering

## Intent Analysis

| Attribute | Value |
|---|---|
| **User Request** | Create a best-in-class Kiro Power for AWS data engineering that generates production-ready Glue jobs, ETL templates, infrastructure patterns, tagging standards, and reusable project scaffolding |
| **Request Type** | New Project |
| **Scope Estimate** | System-wide (multi-component Power with MCP server, steering files, documentation, and templates) |
| **Complexity Estimate** | Complex (multiple interacting components, enterprise standards, modular architecture) |

---

## Functional Requirements

### FR-01: MCP Server Integration
- **Description**: Wrap the official `awslabs/aws-data-engineering-mcp-server` as the Power's MCP backend
- **Acceptance Criteria**:
  - Power configuration references the awslabs MCP server
  - All MCP tools from the server are accessible through the Power's `use` action
  - Server auto-starts when Power is activated

### FR-02: Interactive Setup Wizard
- **Description**: When activated, the Power presents an interactive wizard that asks users what they need, then scaffolds accordingly
- **Acceptance Criteria**:
  - Wizard asks about project type (single job, multi-pipeline, full platform)
  - Wizard asks about services needed (Glue, Step Functions, S3, Athena, Redshift, Lake Formation, EventBridge)
  - Wizard asks about environment configuration (dev, staging, prod)
  - Based on answers, generates appropriate project structure
  - Modular — user picks components to include

### FR-03: Project Scaffolding (Modular)
- **Description**: Generate project structure based on user selections from the wizard
- **Components available for selection**:
  - AWS Glue PySpark jobs
  - AWS Glue Python Shell jobs
  - Step Functions orchestration
  - S3 bucket configurations (raw/processed/curated layers)
  - Athena query templates
  - Redshift integration patterns
  - Lake Formation permission setup
  - EventBridge scheduling rules
  - Shared libraries (common utilities, data quality, logging)
- **Acceptance Criteria**:
  - Each component is independently selectable
  - Selected components generate with proper inter-dependencies
  - Generated structure follows enterprise conventions

### FR-04: AWS CDK Infrastructure (TypeScript)
- **Description**: All infrastructure is defined using AWS CDK with TypeScript
- **Acceptance Criteria**:
  - CDK stacks for each selected component
  - Proper construct hierarchy (L2/L3 constructs preferred)
  - Multi-environment support (dev/staging/prod) via CDK context or stages
  - Stack outputs for cross-stack references

### FR-05: Glue Job Code Generation
- **Description**: Generate production-ready Glue job code in PySpark and Python Shell
- **Acceptance Criteria**:
  - PySpark jobs follow Glue best practices (GlueContext, DynamicFrame, bookmarks)
  - Python Shell jobs for lightweight operations
  - Proper argument parsing (getResolvedOptions)
  - Structured logging with correlation IDs
  - Error handling with retry logic
  - Type hints and comprehensive docstrings

### FR-06: Enterprise Tagging Standards
- **Description**: Enforce enterprise tagging with customization capability
- **Default Tags** (enterprise baseline):
  - Environment, Project, Owner, CostCenter
  - DataClassification, Compliance, Team, Pipeline, RetentionPolicy
- **Acceptance Criteria**:
  - All CDK resources tagged with enterprise defaults
  - Tag values configurable per environment
  - Custom tags addable via configuration
  - Tag validation (required tags enforced)

### FR-07: Data Catalog and Schema Management
- **Description**: Include Glue Data Catalog table definitions and schema evolution patterns
- **Acceptance Criteria**:
  - Catalog database and table definitions in CDK
  - Schema versioning patterns
  - Schema evolution handling in job code (additive changes, backward compatibility)
  - Partition management patterns

### FR-08: Multi-Environment CI/CD Pipeline
- **Description**: Generate CI/CD pipeline templates with dev → staging → prod flow
- **Acceptance Criteria**:
  - Pipeline definition (CodePipeline or GitHub Actions)
  - Build stage (lint, test, package)
  - Deploy to dev (automatic)
  - Deploy to staging (automatic with integration tests)
  - Deploy to prod (manual approval gate)
  - Rollback capability

### FR-09: Testing Patterns
- **Description**: Generate test infrastructure for unit, integration, and data quality tests
- **Acceptance Criteria**:
  - Unit tests with pytest and mocked Spark contexts
  - Integration tests using Glue Docker containers (amazon/aws-glue-libs)
  - Data quality tests (schema validation, null checks, referential integrity)
  - Test fixtures and sample data generators
  - pytest configuration with markers for test categories

### FR-10: Steering Files for Code Standards
- **Description**: Include steering files that guide all subsequent code generation to follow data engineering best practices
- **Acceptance Criteria**:
  - Steering file for Glue job patterns
  - Steering file for CDK infrastructure patterns
  - Steering file for testing standards
  - Steering file for naming conventions
  - Files automatically loaded when Power is active

---

## Non-Functional Requirements

### NFR-01: Best Practices Enforcement
- **Code Quality**: Logging, error handling, type hints, docstrings in all generated code
- **Performance**: Partitioning strategies, pushdown predicates, bookmark management, DPU optimization guidance
- **Data Quality**: Schema validation, null/duplicate checks, data freshness monitoring
- **Observability**: CloudWatch metrics, custom dashboards, alerting on job failures and data quality issues

### NFR-02: Security (SECURITY Extension Enabled)
- All security baseline rules (SECURITY-01 through SECURITY-15) enforced
- Key areas for this project:
  - SECURITY-01: S3 encryption, Glue job encryption, data in transit (TLS)
  - SECURITY-03: Structured logging in all Glue jobs
  - SECURITY-06: Least-privilege IAM roles for Glue jobs, Step Functions, EventBridge
  - SECURITY-09: No hardcoded credentials, secrets via Secrets Manager/SSM
  - SECURITY-10: Pinned dependency versions, lock files
  - SECURITY-14: CloudWatch alerting on security events

### NFR-03: Modularity and Extensibility
- Power must be modular — teams can customize after initial scaffolding
- Templates should be overridable
- Configuration-driven behavior (not hardcoded)

### NFR-04: Documentation
- POWER.md with comprehensive usage documentation
- Steering files with inline guidance
- Generated code includes README per component
- Architecture decision records for key patterns

### NFR-05: Target Audience Adaptability
- Adaptable to individual data engineers, teams, and platform teams
- Complexity scales with user selection (simple → enterprise)
- Clear documentation for each complexity level

---

## Technical Decisions

| Decision | Choice | Rationale |
|---|---|---|
| IaC Tool | AWS CDK (TypeScript) | Strong typing, construct reuse, team preference |
| MCP Server | awslabs/aws-data-engineering-mcp-server | Official AWS Labs, maintained, comprehensive |
| Glue Languages | PySpark + Python Shell | Covers 95% of use cases, team expertise |
| Project Structure | Modular (user selects) | Maximum flexibility for different team needs |
| CI/CD | Multi-environment with approvals | Production safety without over-engineering |
| Testing | Unit + Integration + Data Quality | Comprehensive without e2e complexity |

---

## Kiro Power Structure (Technical)

A Kiro Power consists of:
1. **POWER.md** — Documentation and usage guide
2. **MCP Server configuration** — Tools accessible through the Power
3. **Steering files** — Guide code generation standards
4. **package.json** — Power metadata and configuration

---

## Extension Configuration

| Extension | Enabled | Decided At |
|---|---|---|
| Security Baseline | Yes | Requirements Analysis |
| Property-Based Testing | Partial (pure functions and serialization only) | Requirements Analysis |
