# Application Design — Consolidated

## Architecture Summary

The **Kiro Power for AWS Data Engineering** is a static package consumed by the Kiro IDE. It consists of 6 components that interact primarily through file-based conventions rather than runtime APIs.

---

## Component Architecture

| # | Component | Purpose | Key Deliverables |
|---|---|---|---|
| C1 | Power Core Package | Root metadata, MCP config, documentation | package.json, POWER.md, mcp.json |
| C2 | Steering Engine | Layered steering files guiding code generation | base-standards.md + domain overlays |
| C3 | Template Library | Reference implementations + composable snippets | templates/reference/ + templates/snippets/ |
| C4 | Interactive Wizard | Adaptive setup flow for project scaffolding | Wizard flow in POWER.md |
| C5 | Configuration System | Project settings, environments, tagging | data-eng-config.yaml schema |
| C6 | Customization Layer | Team overrides and extension points | Override directory + team config |

---

## Package Structure

```
kiro-powers-aws-data-engineering/
├── package.json                    # Power metadata
├── POWER.md                        # Documentation + wizard flow
├── mcp.json                        # MCP server configuration
├── steering/                       # Steering files (C2)
│   ├── base-standards.md           # Always active (inclusion: always)
│   ├── glue-patterns.md            # fileMatch: **/glue/**, **/*_job.py
│   ├── cdk-patterns.md             # fileMatch: **/cdk/**, **/infra/**
│   ├── testing-patterns.md         # fileMatch: **/tests/**
│   ├── cicd-patterns.md            # fileMatch: **/.github/**, **/pipeline/**
│   └── mcp-tool-guidance.md        # fileMatch: manual (loaded on demand)
├── templates/                      # Template Library (C3)
│   ├── reference/                  # Full working examples
│   │   ├── glue/
│   │   │   ├── pyspark-job/        # Complete PySpark job
│   │   │   └── python-shell-job/   # Complete Python Shell job
│   │   ├── cdk/
│   │   │   ├── glue-stack/         # Glue CDK stack
│   │   │   ├── s3-datalake/        # S3 data lake layers
│   │   │   ├── step-functions/     # Step Functions orchestration
│   │   │   ├── eventbridge/        # EventBridge scheduling
│   │   │   └── catalog/            # Glue Data Catalog
│   │   ├── testing/                # Test infrastructure
│   │   └── cicd/                   # CI/CD pipelines
│   ├── snippets/                   # Composable code blocks
│   │   ├── logging/                # Structured logging
│   │   ├── error-handling/         # Error handling patterns
│   │   ├── data-quality/           # DQ check patterns
│   │   ├── observability/          # CloudWatch metrics
│   │   └── config/                 # Configuration management
│   └── config/                     # Configuration templates
│       ├── data-eng-config.template.yaml
│       ├── tagging-defaults.yaml
│       ├── environments.yaml
│       └── team-config.template.yaml
└── README.md                       # Repository documentation
```

---

## Key Design Decisions

### 1. Layered Steering (C2)
- **Base steering** (`inclusion: always`) — enforces universal standards (tagging, naming, logging, security)
- **Domain overlays** (`inclusion: fileMatch`) — activate contextually when user works on specific file types
- **Benefit**: Minimal context usage when not needed, full guidance when relevant

### 2. Hybrid Templates (C3)
- **Reference implementations** — complete working examples for complex patterns (Glue jobs, CDK stacks)
- **Composable snippets** — small reusable blocks for common utilities (logging, error handling)
- **Benefit**: AI can adapt full examples for complex cases, or compose from snippets for simple additions

### 3. Adaptive Wizard (C4)
- **Simple mode** (3-4 questions) — quick start with opinionated defaults
- **Advanced mode** (10+ questions) — full control for experienced users
- **Benefit**: Low friction for individual engineers, full power for team leads

### 4. Configuration + Steering Activation (C4/C5)
- Wizard generates `data-eng-config.yaml` for project settings
- Wizard also determines which steering overlays to activate
- **Benefit**: Settings persist in config file, code quality enforced via steering

### 5. Override + Layering Customization (C6)
- **Override files** — direct template replacement for full control
- **Configuration layering** — Power defaults < team config < project config
- **Benefit**: Teams can customize at any level without forking the Power

### 6. MCP Integration (C1/C2)
- **Passthrough** — all MCP tools directly accessible
- **Documented workflows** — POWER.md shows how to combine tools
- **Steering guidance** — mcp-tool-guidance.md tells AI when to use which tool
- **Benefit**: Full tool access with intelligent guidance

---

## Service Orchestration Summary

| Service | Trigger | Components Involved | Output |
|---|---|---|---|
| S1: Activation | User activates Power | C1, C2 | Power ready, MCP connected |
| S2: Scaffolding | User requests new project | C4, C5, C3, C2 | Generated project structure |
| S3: Code Gen Guidance | User works on files | C2, C5, C6 | Context-aware code generation |
| S4: Customization | Team configures overrides | C6, C5, C2 | Customized Power behavior |
| S5: MCP Orchestration | User needs AWS operations | C1, C2, MCP Server | AWS tool execution |

---

## Security Compliance (Application Design Level)

| Security Rule | Applicability | Design Decision |
|---|---|---|
| SECURITY-01 | N/A at Power level | Enforced in generated CDK templates (S3 encryption, Glue security config) |
| SECURITY-03 | Applicable | Structured logging in all generated job code (base-standards.md enforces) |
| SECURITY-06 | N/A at Power level | Enforced in generated IAM roles (cdk-patterns.md enforces least-privilege) |
| SECURITY-09 | Applicable | No hardcoded credentials in templates; secrets via Secrets Manager pattern |
| SECURITY-10 | Applicable | Pinned dependencies in generated requirements.txt/package.json |
| SECURITY-11 | Applicable | Security patterns isolated in dedicated steering files and snippets |
| SECURITY-15 | Applicable | Error handling patterns in all generated code (base-standards.md enforces) |

**Note**: Most security rules apply to the *generated output* (user's project), not the Power package itself. Steering files and templates enforce security in generated code.
