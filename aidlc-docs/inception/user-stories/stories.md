# User Stories

## Epic 1: Power Activation and Setup Wizard

### US-01: Activate the Data Engineering Power
**As a** data engineer (Priya)
**I want to** activate the AWS Data Engineering Power in Kiro
**So that** I have access to data engineering tools and documentation

**Acceptance Criteria:**
1. Given I have Kiro open, When I activate the Power, Then the MCP server (awslabs/aws-data-engineering-mcp-server) starts successfully
2. Given the Power is activated, When I check available tools, Then I see all data engineering MCP tools listed
3. Given the Power is activated, When I read POWER.md, Then I see comprehensive documentation on usage
4. Given the Power is activated, When steering files load, Then code generation follows data engineering best practices
5. Given activation fails, When the MCP server is unavailable, Then I see a clear error message with troubleshooting steps

**Personas**: Priya, Marcus, Jordan

---

### US-02: Start Interactive Setup Wizard (Simple Mode)
**As a** data engineer (Priya)
**I want to** answer a few quick questions to scaffold a new data pipeline project
**So that** I can start writing business logic within minutes

**Acceptance Criteria:**
1. Given I activate the Power, When I request a new project, Then the wizard starts with 3-4 essential questions
2. Given I'm in simple mode, When I answer project name and pipeline type, Then smart defaults are applied for everything else
3. Given smart defaults are applied, When I review the generated structure, Then it includes logging, error handling, and tagging automatically
4. Given I complete the wizard, When scaffolding finishes, Then I have a working project structure ready for business logic
5. Given I want more control, When I select "advanced options", Then I'm presented with additional configuration questions

**Personas**: Priya

---

### US-03: Start Interactive Setup Wizard (Advanced Mode)
**As a** team lead (Marcus)
**I want to** configure every aspect of the project scaffolding
**So that** the generated project matches our team's specific standards

**Acceptance Criteria:**
1. Given I select advanced options, When the wizard expands, Then I see 10+ configuration questions covering all aspects
2. Given I'm in advanced mode, When I configure services, Then I can select specific AWS services (Glue, Step Functions, S3, Athena, Redshift, Lake Formation, EventBridge)
3. Given I'm in advanced mode, When I configure environments, Then I can define custom environment names and configurations
4. Given I'm in advanced mode, When I configure tagging, Then I can add/remove/modify enterprise tags
5. Given I'm in advanced mode, When I configure testing, Then I can select test types (unit, integration, data quality)
6. Given I complete advanced setup, When scaffolding finishes, Then all my selections are reflected in the generated project

**Personas**: Marcus, Jordan

---

### US-04: Select Modular Components
**As a** data engineer (Priya)
**I want to** pick only the components I need for my specific pipeline
**So that** I don't get unnecessary boilerplate for services I won't use

**Acceptance Criteria:**
1. Given I'm in the wizard, When I see the component list, Then each component is independently selectable
2. Given I select only "Glue PySpark job + S3", When scaffolding completes, Then only those components are generated
3. Given I select multiple components, When they have dependencies, Then dependencies are automatically included with explanation
4. Given I deselect a component, When it has dependents, Then I'm warned about the impact
5. Given I select components, When scaffolding completes, Then inter-component wiring (IAM roles, references) is correct

**Personas**: Priya, Marcus

---

## Epic 2: Glue Job Code Generation

### US-05: Generate PySpark Glue Job
**As a** data engineer (Priya)
**I want to** generate a production-ready PySpark Glue job with best practices baked in
**So that** I only need to write the transformation logic

**Acceptance Criteria:**
1. Given I request a new PySpark job, When it's generated, Then it includes GlueContext initialization with proper configuration
2. Given the job is generated, When I review the code, Then it has structured logging with correlation IDs
3. Given the job is generated, When I review error handling, Then it has try/except with proper cleanup and job bookmark management
4. Given the job is generated, When I review arguments, Then it uses getResolvedOptions with typed parameters
5. Given the job is generated, When I review the code, Then it has type hints and comprehensive docstrings
6. Given the job is generated, When I review performance patterns, Then it includes pushdown predicates and partition handling

**Personas**: Priya

---

### US-06: Generate Python Shell Job
**As a** data engineer (Priya)
**I want to** generate a Python Shell Glue job for lightweight operations
**So that** I can handle non-Spark tasks (API calls, small file processing, notifications)

**Acceptance Criteria:**
1. Given I request a Python Shell job, When it's generated, Then it's configured for 1 DPU (or fraction)
2. Given the job is generated, When I review the code, Then it has proper boto3 session management
3. Given the job is generated, When I review the code, Then it includes retry logic for API calls
4. Given the job is generated, When I review the code, Then it has structured logging matching PySpark job format
5. Given the job is generated, When I review the code, Then it handles secrets via Secrets Manager (not hardcoded)

**Personas**: Priya

---

### US-07: Generate Job with Data Quality Checks
**As a** data engineer (Priya)
**I want to** include data quality validation in my Glue job
**So that** bad data is caught before it reaches downstream consumers

**Acceptance Criteria:**
1. Given I enable data quality, When the job is generated, Then it includes schema validation against expected schema
2. Given data quality is enabled, When the job runs, Then it checks for null values in required columns
3. Given data quality is enabled, When the job runs, Then it checks for duplicate records based on key columns
4. Given data quality is enabled, When validation fails, Then the job logs detailed failure metrics and optionally halts
5. Given data quality is enabled, When validation passes, Then metrics are published to CloudWatch
6. Given I configure thresholds, When failures exceed threshold, Then alerts are triggered

**Personas**: Priya, Marcus

---

### US-08: Generate Job with Observability
**As a** data engineer (Priya)
**I want to** have CloudWatch metrics and alerting automatically configured for my Glue job
**So that** I know immediately when something goes wrong

**Acceptance Criteria:**
1. Given observability is enabled, When the job is generated, Then custom CloudWatch metrics are emitted (records processed, duration, errors)
2. Given observability is enabled, When CDK is generated, Then CloudWatch alarms are defined for job failures
3. Given observability is enabled, When CDK is generated, Then a dashboard is created showing job health
4. Given the job fails, When the alarm triggers, Then notification is sent (SNS topic configured)
5. Given the job succeeds, When metrics are published, Then I can track trends over time

**Personas**: Priya, Marcus, Jordan

---

## Epic 3: Infrastructure Generation (CDK TypeScript)

### US-09: Generate CDK Stack for Glue Job
**As a** data engineer (Priya)
**I want to** have CDK infrastructure automatically generated for my Glue job
**So that** I don't need to manually write IAM roles, job definitions, and triggers

**Acceptance Criteria:**
1. Given I scaffold a Glue job, When CDK is generated, Then it includes a Glue Job construct with proper configuration
2. Given CDK is generated, When I review IAM, Then the role follows least-privilege (only permissions the job needs)
3. Given CDK is generated, When I review encryption, Then S3 buckets have encryption at rest and job uses security configuration
4. Given CDK is generated, When I review the stack, Then all resources are tagged with enterprise defaults
5. Given CDK is generated, When I deploy to dev, Then it creates all resources successfully
6. Given multi-environment is configured, When I deploy, Then environment-specific values are applied via CDK context

**Personas**: Priya, Marcus

---

### US-10: Generate S3 Data Lake Structure
**As a** data engineer (Priya)
**I want to** have S3 buckets configured with proper data lake layers (raw/processed/curated)
**So that** data flows through a well-organized lake architecture

**Acceptance Criteria:**
1. Given I select S3 component, When CDK is generated, Then buckets are created for raw, processed, and curated layers
2. Given buckets are created, When I review configuration, Then encryption at rest is enabled (SSE-S3 or KMS)
3. Given buckets are created, When I review policies, Then public access is blocked
4. Given buckets are created, When I review lifecycle rules, Then appropriate retention policies are configured
5. Given buckets are created, When I review access logging, Then server access logging is enabled
6. Given buckets are created, When I review naming, Then they follow the team's naming convention

**Personas**: Priya, Marcus, Jordan

---

### US-11: Generate Step Functions Orchestration
**As a** data engineer (Priya)
**I want to** have Step Functions state machine generated to orchestrate my ETL pipeline
**So that** multiple Glue jobs run in the correct order with error handling

**Acceptance Criteria:**
1. Given I select Step Functions, When CDK is generated, Then a state machine definition is created
2. Given the state machine is generated, When I review it, Then jobs execute in the defined order with proper dependencies
3. Given the state machine is generated, When a job fails, Then retry logic is configured with exponential backoff
4. Given the state machine is generated, When all retries fail, Then a failure notification is sent
5. Given the state machine is generated, When I review IAM, Then the execution role has least-privilege permissions
6. Given the state machine is generated, When I review logging, Then execution history logging is enabled

**Personas**: Priya, Marcus

---

### US-12: Generate EventBridge Scheduling
**As a** data engineer (Priya)
**I want to** have EventBridge rules generated to schedule my pipeline execution
**So that** pipelines run on a defined schedule without manual intervention

**Acceptance Criteria:**
1. Given I configure scheduling, When CDK is generated, Then an EventBridge rule is created with the specified cron/rate expression
2. Given the rule is created, When it triggers, Then it starts the Step Functions execution (or Glue job directly)
3. Given the rule is created, When I review it, Then it's tagged and named following conventions
4. Given I need multiple schedules, When I configure them, Then each schedule is independently manageable
5. Given a schedule fails to trigger, When monitoring detects it, Then an alert is raised

**Personas**: Priya, Marcus

---

### US-13: Generate Multi-Environment Configuration
**As a** team lead (Marcus)
**I want to** have CDK configured for dev, staging, and prod environments
**So that** we can safely promote changes through environments

**Acceptance Criteria:**
1. Given multi-env is configured, When I review CDK, Then environment-specific values are parameterized (DPU count, instance sizes, retention)
2. Given multi-env is configured, When I deploy to dev, Then it uses dev-specific settings (lower DPU, shorter retention)
3. Given multi-env is configured, When I deploy to prod, Then it uses prod settings (higher DPU, longer retention, stricter security)
4. Given multi-env is configured, When I review stack names, Then they include environment identifier
5. Given multi-env is configured, When I review tags, Then Environment tag is automatically set per deployment target

**Personas**: Marcus, Jordan

---

## Epic 4: Tagging and Governance

### US-14: Apply Enterprise Tagging Standards
**As a** platform engineer (Jordan)
**I want to** have all generated resources tagged with enterprise standards automatically
**So that** cost allocation, compliance, and ownership are always tracked

**Acceptance Criteria:**
1. Given enterprise tagging is enabled, When any CDK resource is generated, Then it includes all required tags (Environment, Project, Owner, CostCenter, DataClassification, Compliance, Team, Pipeline, RetentionPolicy)
2. Given tags are applied, When I review values, Then they're populated from project configuration
3. Given a required tag is missing, When CDK synth runs, Then validation fails with a clear error message
4. Given I need custom tags, When I add them to configuration, Then they're applied to all resources
5. Given tags are configured, When I review across environments, Then environment-specific values are correct

**Personas**: Jordan, Marcus

---

### US-15: Customize Tagging Strategy
**As a** team lead (Marcus)
**I want to** add team-specific tags beyond the enterprise defaults
**So that** our team can track additional metadata relevant to our domain

**Acceptance Criteria:**
1. Given I want custom tags, When I modify the tag configuration, Then new tags are added to all resources
2. Given I add a custom tag, When I define it as required, Then validation enforces its presence
3. Given I add a custom tag, When I define it as optional, Then it's applied when provided but doesn't block deployment
4. Given enterprise defaults exist, When I add custom tags, Then enterprise tags are preserved (not overwritten)
5. Given I modify tag values, When I redeploy, Then updated values are applied to existing resources

**Personas**: Marcus, Jordan

---

## Epic 5: Testing Infrastructure

### US-16: Generate Unit Tests
**As a** data engineer (Priya)
**I want to** have unit tests generated alongside my Glue job code
**So that** I can validate transformation logic without running a full Spark cluster

**Acceptance Criteria:**
1. Given a Glue job is generated, When I check the test directory, Then corresponding unit test files exist
2. Given unit tests exist, When I run them, Then they use mocked SparkSession/GlueContext
3. Given unit tests exist, When I review them, Then they test the core transformation logic
4. Given unit tests exist, When I run pytest, Then they execute in seconds (no external dependencies)
5. Given unit tests exist, When I review fixtures, Then sample data generators are provided
6. Given I add new transformations, When I follow the pattern, Then I can easily add new test cases

**Personas**: Priya

---

### US-17: Generate Integration Tests
**As a** data engineer (Priya)
**I want to** have integration tests that run against a local Glue environment
**So that** I can validate my job works end-to-end before deploying

**Acceptance Criteria:**
1. Given integration tests are configured, When I check the setup, Then Docker Compose with aws-glue-libs image is provided
2. Given the Docker environment is running, When I execute integration tests, Then they run against a real Spark context
3. Given integration tests exist, When they run, Then they test full job execution with sample data
4. Given integration tests exist, When they run, Then they validate output schema and data correctness
5. Given integration tests exist, When I review pytest markers, Then they're marked as `integration` (separable from unit tests)

**Personas**: Priya, Marcus

---

### US-18: Generate Data Quality Tests
**As a** data engineer (Priya)
**I want to** have data quality test definitions generated for my pipeline
**So that** I can validate data correctness at each stage

**Acceptance Criteria:**
1. Given data quality tests are configured, When I review them, Then they include schema validation tests
2. Given data quality tests exist, When they run, Then they check null constraints on required fields
3. Given data quality tests exist, When they run, Then they check uniqueness constraints on key fields
4. Given data quality tests exist, When they run, Then they check referential integrity where applicable
5. Given data quality tests exist, When they run, Then they check value ranges and business rules
6. Given data quality tests fail, When I review output, Then I see which specific checks failed with details

**Personas**: Priya, Marcus

---

## Epic 6: CI/CD Pipeline

### US-19: Generate Multi-Environment CI/CD Pipeline
**As a** team lead (Marcus)
**I want to** have a CI/CD pipeline generated that promotes changes through dev → staging → prod
**So that** deployments are safe, tested, and auditable

**Acceptance Criteria:**
1. Given CI/CD is configured, When I review the pipeline, Then it has build, test, and deploy stages
2. Given the pipeline runs, When code is pushed, Then it runs linting and unit tests automatically
3. Given tests pass, When deploying to dev, Then it deploys automatically without approval
4. Given dev deployment succeeds, When promoting to staging, Then integration tests run automatically
5. Given staging tests pass, When promoting to prod, Then a manual approval gate is required
6. Given deployment fails, When I review, Then rollback instructions are clear
7. Given the pipeline is generated, When I review it, Then it uses pinned tool versions (no `latest` tags)

**Personas**: Marcus, Jordan

---

### US-20: Generate Build and Package Configuration
**As a** data engineer (Priya)
**I want to** have build configuration that packages my Glue job correctly
**So that** dependencies are bundled and the job is deployable

**Acceptance Criteria:**
1. Given build config is generated, When I run the build, Then Python dependencies are packaged into a wheel/zip
2. Given build config is generated, When I review it, Then dependency versions are pinned in requirements.txt/pyproject.toml
3. Given build config is generated, When I run linting, Then code style is checked (black, ruff, mypy)
4. Given build config is generated, When I run tests, Then pytest executes with proper configuration
5. Given build config is generated, When packaging completes, Then artifacts are ready for S3 upload

**Personas**: Priya, Marcus

---

## Epic 7: Data Catalog and Schema Management

### US-21: Generate Glue Data Catalog Definitions
**As a** data engineer (Priya)
**I want to** have Glue Data Catalog database and table definitions generated in CDK
**So that** my data is discoverable and queryable via Athena

**Acceptance Criteria:**
1. Given I configure a data catalog, When CDK is generated, Then Glue Database and Table constructs are created
2. Given tables are defined, When I review schemas, Then column types and descriptions are specified
3. Given tables are defined, When I review partitions, Then partition keys are configured correctly
4. Given tables are defined, When I deploy, Then tables are queryable via Athena immediately
5. Given tables are defined, When I review SerDe, Then the correct serialization format is configured (Parquet, JSON, CSV)

**Personas**: Priya, Marcus

---

### US-22: Handle Schema Evolution
**As a** data engineer (Priya)
**I want to** have schema evolution patterns in my Glue job code
**So that** additive schema changes don't break existing pipelines

**Acceptance Criteria:**
1. Given schema evolution is enabled, When new columns are added upstream, Then the job handles them gracefully (additive)
2. Given schema evolution is enabled, When a column type changes, Then the job logs a warning and applies safe casting
3. Given schema evolution is enabled, When a required column is removed, Then the job fails with a clear error
4. Given schema evolution is enabled, When I review the pattern, Then it uses schema comparison logic
5. Given schema changes occur, When the job completes, Then schema version metadata is updated in the catalog

**Personas**: Priya, Marcus

---

## Epic 8: Team Customization

### US-23: Override Default Templates
**As a** team lead (Marcus)
**I want to** override the Power's default templates with team-specific versions
**So that** generated code matches our team's conventions exactly

**Acceptance Criteria:**
1. Given I want to customize, When I create override files in the designated directory, Then the Power uses my templates instead of defaults
2. Given I override a template, When a team member scaffolds a project, Then they get my customized version
3. Given I override a template, When the Power updates, Then my overrides are preserved
4. Given I partially override, When some templates are custom and some are default, Then both work correctly
5. Given I make an error in a template, When scaffolding runs, Then I get a clear validation error

**Personas**: Marcus

---

### US-24: Add Custom Components
**As a** team lead (Marcus)
**I want to** add new component types to the Power's module library
**So that** our team can scaffold domain-specific patterns not in the defaults

**Acceptance Criteria:**
1. Given I create a custom component, When I follow the component specification, Then it appears in the wizard's component list
2. Given a custom component exists, When a team member selects it, Then it scaffolds correctly
3. Given a custom component has dependencies, When selected, Then dependencies are resolved automatically
4. Given I update a custom component, When team members scaffold, Then they get the latest version
5. Given a custom component conflicts with a default, When both are present, Then the custom version takes precedence

**Personas**: Marcus, Jordan

---

### US-25: Share Team Configuration
**As a** team lead (Marcus)
**I want to** share my team's Power configuration with all team members
**So that** everyone uses the same standards without manual setup

**Acceptance Criteria:**
1. Given I configure the Power for my team, When I export the configuration, Then it's a shareable file (committed to repo)
2. Given a team config exists in the repo, When a new team member activates the Power, Then team settings are automatically applied
3. Given team config is version-controlled, When I update it, Then team members get updates on next activation
4. Given team config exists, When a member wants personal overrides, Then they can layer personal config on top
5. Given multiple team configs exist, When there's a conflict, Then precedence rules are clear and documented

**Personas**: Marcus

---

### US-26: Modify Standards and Governance Rules
**As a** platform engineer (Jordan)
**I want to** define organization-wide standards that all teams must follow
**So that** governance is enforced consistently across the data platform

**Acceptance Criteria:**
1. Given I define org standards, When any team uses the Power, Then org standards are enforced as minimum requirements
2. Given org standards exist, When a team adds their own standards, Then team standards layer on top (don't weaken org standards)
3. Given org standards include required tags, When a team tries to remove them, Then the Power prevents it
4. Given org standards include security rules, When code is generated, Then security patterns are always included
5. Given I update org standards, When teams next use the Power, Then updated standards are enforced
6. Given a team violates org standards, When validation runs, Then clear violation messages are shown

**Personas**: Jordan

---

## Epic 9: Integration with Existing Workflows

### US-27: Integrate with Existing Data Pipelines
**As a** data engineer (Priya)
**I want to** scaffold a new job that integrates with my existing pipeline
**So that** the new job fits into the current data flow without manual wiring

**Acceptance Criteria:**
1. Given I have existing pipelines, When I scaffold a new job, Then I can specify upstream/downstream dependencies
2. Given dependencies are specified, When CDK is generated, Then IAM permissions include access to upstream outputs
3. Given dependencies are specified, When Step Functions is generated, Then the new job is placed correctly in the workflow
4. Given I specify an S3 source, When the job is generated, Then it reads from the correct path with proper partitioning
5. Given I specify a catalog table as source, When the job is generated, Then it reads via the Data Catalog

**Personas**: Priya, Marcus

---

### US-28: Integrate with Monitoring Systems
**As a** platform engineer (Jordan)
**I want to** have generated pipelines integrate with our existing monitoring stack
**So that** all data pipelines are visible in our central monitoring dashboard

**Acceptance Criteria:**
1. Given monitoring integration is configured, When a job is generated, Then it emits metrics to the configured CloudWatch namespace
2. Given monitoring integration is configured, When alarms are generated, Then they notify the configured SNS topics
3. Given monitoring integration is configured, When dashboards are generated, Then they're added to the team's existing dashboard
4. Given we use custom metric namespaces, When I configure them, Then all generated jobs use the correct namespace
5. Given we have existing alerting rules, When new jobs are added, Then they follow the same alerting patterns

**Personas**: Jordan, Marcus

---

### US-29: Integrate with Git Workflows
**As a** data engineer (Priya)
**I want to** have the scaffolded project ready for our Git workflow
**So that** I can immediately create a branch and start working

**Acceptance Criteria:**
1. Given a project is scaffolded, When I check the structure, Then .gitignore is configured for Python/CDK/Glue artifacts
2. Given a project is scaffolded, When I check the repo, Then a README.md explains the project structure and how to develop
3. Given a project is scaffolded, When I check CI config, Then it's configured for our branching strategy
4. Given a project is scaffolded, When I check pre-commit hooks, Then linting and formatting run on commit
5. Given a project is scaffolded, When I create a PR, Then PR template includes data pipeline checklist

**Personas**: Priya, Marcus

---

### US-30: Integrate with Lake Formation
**As a** platform engineer (Jordan)
**I want to** have generated infrastructure include Lake Formation permission grants
**So that** data access is governed through fine-grained permissions

**Acceptance Criteria:**
1. Given Lake Formation is selected, When CDK is generated, Then database and table permissions are defined
2. Given permissions are defined, When I review them, Then they follow least-privilege (only grant what the job needs)
3. Given permissions are defined, When the job runs, Then it can access only its designated tables
4. Given a new table is added, When I update the configuration, Then permissions are extended appropriately
5. Given cross-account access is needed, When I configure it, Then Lake Formation cross-account grants are generated

**Personas**: Jordan

---

## Story-Persona Mapping

| Story | Priya (Engineer) | Marcus (Team Lead) | Jordan (Platform) |
|---|---|---|---|
| US-01 | Primary | Secondary | Secondary |
| US-02 | Primary | — | — |
| US-03 | — | Primary | Secondary |
| US-04 | Primary | Secondary | — |
| US-05 | Primary | — | — |
| US-06 | Primary | — | — |
| US-07 | Primary | Secondary | — |
| US-08 | Primary | Secondary | Secondary |
| US-09 | Primary | Secondary | — |
| US-10 | Primary | Secondary | Secondary |
| US-11 | Primary | Secondary | — |
| US-12 | Primary | Secondary | — |
| US-13 | — | Primary | Secondary |
| US-14 | — | — | Primary |
| US-15 | — | Primary | Secondary |
| US-16 | Primary | — | — |
| US-17 | Primary | Secondary | — |
| US-18 | Primary | Secondary | — |
| US-19 | — | Primary | Secondary |
| US-20 | Primary | Secondary | — |
| US-21 | Primary | Secondary | — |
| US-22 | Primary | Secondary | — |
| US-23 | — | Primary | — |
| US-24 | — | Primary | Secondary |
| US-25 | — | Primary | — |
| US-26 | — | — | Primary |
| US-27 | Primary | Secondary | — |
| US-28 | — | Secondary | Primary |
| US-29 | Primary | Secondary | — |
| US-30 | — | — | Primary |
