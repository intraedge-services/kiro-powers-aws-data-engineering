# kiro-powers-aws-data-engineering

A Kiro Power that accelerates AWS data engineering development by generating production-ready Glue jobs, ETL templates, infrastructure patterns, tagging standards, and reusable project scaffolding.

## Overview

This Power provides:
- **Interactive Setup Wizard** — Scaffold data engineering projects with a few questions
- **Steering Files** — Automatically guide code generation to follow best practices
- **Reference Templates** — Production-ready PySpark jobs, CDK stacks, and test infrastructure
- **MCP Integration** — Access AWS data engineering tools via the awslabs MCP server

## Quick Start

1. Install this Power in Kiro
2. Activate the Power
3. Ask Kiro to create a new data engineering project
4. Answer the wizard questions
5. Start building your pipeline

## Structure

```
├── POWER.md              # Full documentation and wizard flow
├── mcp.json              # MCP server configuration
├── package.json          # Power metadata
├── steering/             # Code generation guidance
│   ├── base-standards.md # Always active
│   ├── glue-patterns.md  # Active for Glue files
│   └── cdk-patterns.md   # Active for CDK files
└── templates/            # Reference implementations
    ├── reference/        # Complete working examples
    ├── snippets/         # Reusable code blocks
    └── config/           # Configuration templates
```

## Target Audience

- **Data Engineers** — Build Glue jobs quickly with best practices
- **Team Leads** — Establish consistent standards across teams
- **Platform Engineers** — Provide self-service data engineering capabilities

## Tech Stack

- **Infrastructure**: AWS CDK v2 (TypeScript)
- **Glue Jobs**: PySpark + Python Shell (Python 3.10+)
- **Testing**: pytest + CDK assertions
- **CI/CD**: GitHub Actions or CodePipeline (multi-environment)

## License

MIT
