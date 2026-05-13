# Components

## Component Overview

The Kiro Power for AWS Data Engineering consists of 6 primary components that work together to provide a comprehensive data engineering development experience.

---

## C1: Power Core Package

**Purpose**: Root package structure and metadata that defines the Power for Kiro's power system.

**Responsibilities**:
- Define Power metadata (name, version, description, keywords)
- Configure MCP server connection (awslabs/aws-data-engineering-mcp-server)
- Provide entry point documentation (POWER.md)
- Register steering files for automatic loading

**Key Files**:
- `package.json` — Power metadata and configuration
- `POWER.md` — Comprehensive documentation and wizard flow
- `mcp.json` — MCP server configuration

**Interfaces**:
- Exposes Power activation to Kiro IDE
- Provides MCP tool access to AI agent
- Loads steering files into agent context

---

## C2: Steering Engine

**Purpose**: Layered steering file system that guides AI code generation to follow data engineering best practices.

**Responsibilities**:
- Provide base steering rules (always active when Power is activated)
- Provide domain-specific overlay steering (activated based on context/file patterns)
- Define coding standards, naming conventions, and architectural patterns
- Guide the AI on when and how to use MCP tools

**Key Files**:
- `steering/base-standards.md` — Always-active base rules (tagging, naming, logging, error handling)
- `steering/glue-patterns.md` — Activated when working with Glue job files (fileMatch: `**/glue/**`, `**/*_job.py`)
- `steering/cdk-patterns.md` — Activated when working with CDK files (fileMatch: `**/cdk/**`, `**/infra/**`)
- `steering/testing-patterns.md` — Activated when working with test files (fileMatch: `**/tests/**`)
- `steering/cicd-patterns.md` — Activated when working with pipeline files (fileMatch: `**/.github/**`, `**/pipeline/**`)
- `steering/mcp-tool-guidance.md` — Guidance on using awslabs MCP tools effectively

**Interfaces**:
- Loaded by Kiro steering system based on inclusion rules
- Base file: `inclusion: always`
- Overlay files: `inclusion: fileMatch` with specific patterns

---

## C3: Template Library

**Purpose**: Collection of reference implementations and composable snippets that serve as the source material for code generation.

**Responsibilities**:
- Provide reference implementations for complex patterns (full working Glue jobs, CDK stacks)
- Provide composable snippets for common utilities (logging setup, error handling, argument parsing)
- Organize templates by AWS service domain
- Support template versioning and updates

**Key Files**:
- `templates/reference/glue/pyspark-job/` — Complete PySpark job reference implementation
- `templates/reference/glue/python-shell-job/` — Complete Python Shell job reference
- `templates/reference/cdk/glue-stack/` — CDK stack for Glue resources
- `templates/reference/cdk/s3-datalake/` — CDK stack for S3 data lake layers
- `templates/reference/cdk/step-functions/` — CDK stack for Step Functions orchestration
- `templates/reference/cdk/eventbridge/` — CDK stack for scheduling
- `templates/reference/cdk/catalog/` — CDK stack for Glue Data Catalog
- `templates/reference/testing/` — Test infrastructure reference
- `templates/reference/cicd/` — CI/CD pipeline reference
- `templates/snippets/logging/` — Structured logging snippets
- `templates/snippets/error-handling/` — Error handling patterns
- `templates/snippets/data-quality/` — Data quality check snippets
- `templates/snippets/observability/` — CloudWatch metrics snippets
- `templates/snippets/config/` — Configuration management snippets

**Interfaces**:
- Referenced by steering files to guide AI code generation
- Used by wizard to determine what to scaffold
- Adaptable by AI based on user's specific requirements

---

## C4: Interactive Wizard

**Purpose**: Adaptive setup flow that collects user requirements and drives project scaffolding.

**Responsibilities**:
- Present initial simple questions (3-4 essential questions)
- Offer advanced options for detailed configuration
- Generate project configuration file (data-eng-config.yaml)
- Determine which steering overlays to activate
- Drive scaffolding based on user selections

**Key Files**:
- Wizard flow defined in `POWER.md` (wizard section)
- `templates/config/data-eng-config.template.yaml` — Configuration template
- Wizard logic guided by steering files

**Interfaces**:
- Triggered when user requests new project scaffolding
- Outputs: `data-eng-config.yaml` (project settings) + steering activation decisions
- Feeds into Template Library for scaffolding execution

---

## C5: Configuration System

**Purpose**: Manages project settings, environment configuration, and tagging standards.

**Responsibilities**:
- Define project configuration schema (data-eng-config.yaml)
- Manage environment-specific settings (dev/staging/prod)
- Enforce enterprise tagging standards with customization
- Support configuration layering (Power defaults → team overrides → project settings)

**Key Files**:
- `templates/config/data-eng-config.template.yaml` — Default configuration template
- `templates/config/tagging-defaults.yaml` — Enterprise tag definitions
- `templates/config/environments.yaml` — Environment configuration template
- Configuration schema documented in POWER.md

**Interfaces**:
- Generated by Wizard (C4) during setup
- Read by Steering Engine (C2) to apply context-specific rules
- Used by Template Library (C3) for variable substitution
- Extensible via team override mechanism (C6)

---

## C6: Customization Layer

**Purpose**: Enables teams to override defaults and extend the Power with custom patterns.

**Responsibilities**:
- Support override directory for template customization (`.kiro/overrides/data-engineering/`)
- Support configuration layering (team config extends Power defaults)
- Preserve overrides across Power updates
- Validate custom templates and configurations
- Document customization patterns and extension points

**Key Files**:
- Documentation in POWER.md (customization section)
- Override detection logic in steering files
- `templates/config/team-config.template.yaml` — Team configuration template

**Interfaces**:
- Override directory: `.kiro/overrides/data-engineering/` in user's workspace
- Team config: `.kiro/data-eng-team-config.yaml` in user's workspace
- Layering precedence: Power defaults < team config < project config
