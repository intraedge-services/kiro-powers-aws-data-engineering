# Tech Stack Decisions — Unit 1: MVP

## Power Package Technology

| Component | Technology | Version | Rationale |
|---|---|---|---|
| Power format | Kiro Power package | Latest | Native Kiro integration |
| MCP server | awslabs/aws-data-engineering-mcp-server | Latest stable | Official AWS Labs, maintained |
| Steering files | Markdown with front-matter | N/A | Kiro native format |
| Configuration | YAML | 1.2 | Human-readable, widely supported |

---

## Generated Code Technology Stack

### Infrastructure (CDK)

| Component | Technology | Version | Rationale |
|---|---|---|---|
| IaC framework | AWS CDK | v2 (latest) | Strong typing, construct reuse, team preference |
| Language | TypeScript | 5.x | Type safety, IDE support, CDK ecosystem |
| Package manager | npm | Latest | CDK standard |
| Testing | Jest + CDK assertions | Latest | CDK native testing |
| Linting | ESLint + Prettier | Latest | TypeScript standard |

### Glue Jobs (Python)

| Component | Technology | Version | Rationale |
|---|---|---|---|
| Runtime | AWS Glue 4.0 | 4.0 | Latest stable, Spark 3.3+ |
| Language | Python | 3.10+ | Glue 4.0 default |
| Spark | PySpark | 3.3.x (Glue 4.0) | Glue-managed |
| Testing | pytest | 7.x+ | Python standard, rich ecosystem |
| Mocking | pytest-mock + pyspark.testing | Latest | Spark context mocking |
| Linting | ruff | Latest | Fast, comprehensive Python linter |
| Type checking | mypy | Latest | Static type analysis |
| Formatting | black | Latest | Opinionated, consistent |
| Package management | pip + requirements.txt | Latest | Glue-compatible (no poetry/pipenv in Glue) |

### Data Quality

| Component | Technology | Version | Rationale |
|---|---|---|---|
| Schema validation | Custom (PySpark schema comparison) | N/A | Lightweight, no extra dependency |
| DQ checks | Custom utility library | N/A | Tailored to Glue patterns |
| Metrics | CloudWatch custom metrics | N/A | AWS native, no extra cost |

### CI/CD (Unit 2 — noted for compatibility)

| Component | Technology | Version | Rationale |
|---|---|---|---|
| Pipeline | GitHub Actions OR CodePipeline | Latest | User choice during wizard |
| Artifact storage | S3 | N/A | Glue script deployment target |
| CDK deployment | cdk deploy | CDK v2 | Native CDK deployment |

---

## Key Technology Decisions

### TD-01: AWS CDK v2 with TypeScript
**Decision**: Use AWS CDK v2 with TypeScript for all infrastructure.
**Rationale**: 
- Strong typing catches errors at compile time
- Rich construct library for AWS services
- L2/L3 constructs reduce boilerplate
- Team preference (from requirements Q2)
- Active community and AWS support

**Alternatives Considered**:
- Terraform: More cloud-agnostic but less AWS-native integration
- CloudFormation: Too verbose, no abstraction
- CDK Python: Less type safety, slower IDE experience

---

### TD-02: Glue 4.0 with PySpark
**Decision**: Target AWS Glue 4.0 with PySpark as primary runtime.
**Rationale**:
- Latest stable Glue version with Spark 3.3
- Python is the dominant language for data engineering
- PySpark handles 95%+ of ETL use cases
- Python Shell for lightweight operations (API calls, notifications)

**Alternatives Considered**:
- Glue 3.0: Older Spark version, fewer features
- Scala Spark: Smaller talent pool, longer development time
- Ray: Too new, limited Glue integration

---

### TD-03: Custom Data Quality (No External Framework)
**Decision**: Use custom DQ utilities rather than Great Expectations or Deequ.
**Rationale**:
- Avoids heavy dependency in Glue jobs (packaging complexity)
- Tailored to Glue patterns (DynamicFrame, Catalog integration)
- Simpler deployment (no extra wheels to package)
- Sufficient for schema validation, null checks, uniqueness, ranges

**Alternatives Considered**:
- Great Expectations: Heavy dependency, complex packaging for Glue
- AWS Glue Data Quality: Limited customization, separate service
- Deequ: Scala-based, doesn't fit PySpark-first approach

---

### TD-04: ruff for Python Linting
**Decision**: Use ruff as the primary Python linter/formatter.
**Rationale**:
- Extremely fast (10-100x faster than flake8 + isort + pycodestyle)
- Replaces multiple tools (flake8, isort, pycodestyle, pydocstyle)
- Active development, growing adoption
- Compatible with black formatting

**Alternatives Considered**:
- flake8 + isort: Slower, multiple tools to configure
- pylint: Very slow, overly opinionated for generated code

---

### TD-05: pytest for Testing
**Decision**: Use pytest as the test framework for all Python tests.
**Rationale**:
- Python standard for testing
- Rich plugin ecosystem (pytest-mock, pytest-cov)
- Fixture system for test data management
- Marker system for test categorization (unit, integration, dq)
- Compatible with Glue Docker testing containers

**Alternatives Considered**:
- unittest: More verbose, less flexible fixtures
- nose2: Less maintained, smaller ecosystem

---

### TD-06: YAML for Configuration
**Decision**: Use YAML for data-eng-config.yaml and all configuration files.
**Rationale**:
- Human-readable and writable
- Supports comments (unlike JSON)
- Widely supported in AWS ecosystem
- Good IDE support with schema validation
- Familiar to data engineers

**Alternatives Considered**:
- JSON: No comments, less readable for complex configs
- TOML: Less familiar to data engineers, limited nesting
- HCL: Terraform-specific, not appropriate here

---

## Dependency Pinning Strategy

### Power Package Dependencies
- MCP server: pinned to specific version in mcp.json
- No runtime dependencies (Power is static content)

### Generated Project Dependencies
- Python packages: exact versions in requirements.txt (e.g., `boto3==1.34.0`)
- CDK packages: exact versions in package.json (e.g., `"aws-cdk-lib": "2.130.0"`)
- Dev dependencies: exact versions (pytest, ruff, mypy, black)
- Lock files: package-lock.json for CDK, no pip lock (requirements.txt is the lock)

### Version Update Strategy
- Power templates updated quarterly with latest stable versions
- Users can override versions in their project config
- Breaking changes documented in POWER.md changelog
