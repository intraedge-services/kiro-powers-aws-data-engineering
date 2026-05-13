# Component Methods

## C1: Power Core Package

### Methods/Operations

| Method | Purpose | Input | Output |
|---|---|---|---|
| `activate()` | Initialize Power, start MCP server, load steering | Power activation event | MCP tools available, steering loaded |
| `getDocumentation()` | Return POWER.md content | None | Markdown documentation |
| `getMcpConfig()` | Return MCP server configuration | None | MCP server connection details |
| `listSteeringFiles()` | Return available steering files with inclusion rules | None | List of steering file paths and rules |

---

## C2: Steering Engine

### Methods/Operations

| Method | Purpose | Input | Output |
|---|---|---|---|
| `loadBaseSteering()` | Load always-active base standards | Power activation | Base rules in agent context |
| `loadOverlay(filePattern)` | Load domain-specific overlay based on file match | Current file path/pattern | Domain rules in agent context |
| `getActiveRules(context)` | Determine which rules apply to current context | File path, project config | Applicable rule set |
| `validateCompliance(code)` | Check generated code against active rules | Code content | Compliance report |

### Steering File Structure (each file)

```markdown
---
inclusion: [always | fileMatch]
fileMatchPattern: [glob pattern] (if fileMatch)
---

# [Domain] Standards

## Rules
[Structured rules for AI to follow]

## Patterns
[Code patterns to use]

## Anti-patterns
[What to avoid]
```

---

## C3: Template Library

### Methods/Operations

| Method | Purpose | Input | Output |
|---|---|---|---|
| `getReference(domain, type)` | Retrieve reference implementation | Domain (glue/cdk/test), type (pyspark/shell/stack) | Complete reference code |
| `getSnippet(category, name)` | Retrieve composable snippet | Category (logging/error/dq), snippet name | Code snippet |
| `listAvailableTemplates()` | List all templates by domain | None | Template catalog |
| `resolveTemplate(template, config)` | Apply configuration to template | Template content, project config | Configured template |

### Template Structure (reference implementations)

```
templates/reference/{domain}/{type}/
├── README.md          # What this template provides
├── src/               # Source code
├── tests/             # Test examples
├── infra/             # CDK infrastructure
└── config/            # Configuration files
```

### Template Structure (snippets)

```
templates/snippets/{category}/
├── README.md          # Snippet catalog and usage
├── {snippet-name}.py  # Python snippet
└── {snippet-name}.ts  # TypeScript snippet (CDK)
```

---

## C4: Interactive Wizard

### Methods/Operations

| Method | Purpose | Input | Output |
|---|---|---|---|
| `startWizard(mode)` | Begin wizard flow | Mode (simple/advanced) | First question set |
| `processAnswers(answers)` | Process user selections | User's answers | Next questions or config |
| `generateConfig(selections)` | Create project configuration | All wizard selections | data-eng-config.yaml content |
| `determineSteeringOverlays(selections)` | Decide which overlays to activate | User selections | List of steering files to activate |
| `executeScaffolding(config)` | Drive project generation | Project configuration | Generated project structure |

### Wizard Flow

```
Simple Mode (3-4 questions):
1. Project name + description
2. Pipeline type (batch/streaming/hybrid)
3. Primary data source and target
4. → Generate with smart defaults

Advanced Mode (additional questions):
5. AWS services to include
6. Environment configuration
7. Tagging customization
8. Testing level
9. CI/CD preferences
10. Observability level
11. → Generate with full customization
```

---

## C5: Configuration System

### Methods/Operations

| Method | Purpose | Input | Output |
|---|---|---|---|
| `loadConfig(projectPath)` | Load project configuration | Project root path | Merged configuration object |
| `mergeConfigs(layers)` | Merge configuration layers | [power defaults, team config, project config] | Final merged config |
| `validateConfig(config)` | Validate configuration against schema | Configuration object | Validation result |
| `getEnvironmentConfig(env)` | Get environment-specific settings | Environment name (dev/staging/prod) | Environment config |
| `getTaggingConfig()` | Get tagging standards | None | Tag definitions and values |
| `validateTags(resources)` | Validate resources have required tags | Resource definitions | Tag compliance report |

### Configuration Schema (data-eng-config.yaml)

```yaml
project:
  name: string
  description: string
  owner: string
  team: string

services:
  glue: boolean
  stepFunctions: boolean
  s3DataLake: boolean
  athena: boolean
  redshift: boolean
  lakeFormation: boolean
  eventbridge: boolean

environments:
  - name: string
    settings: object

tagging:
  required: [tag definitions]
  optional: [tag definitions]
  custom: [tag definitions]

testing:
  unit: boolean
  integration: boolean
  dataQuality: boolean

cicd:
  provider: string (github-actions | codepipeline)
  environments: [string]
  approvalGates: [string]

observability:
  metrics: boolean
  dashboards: boolean
  alerting: boolean
```

---

## C6: Customization Layer

### Methods/Operations

| Method | Purpose | Input | Output |
|---|---|---|---|
| `detectOverrides(workspacePath)` | Find override files in workspace | Workspace root | List of override files |
| `applyOverrides(defaults, overrides)` | Merge overrides with defaults | Default templates, override files | Customized templates |
| `loadTeamConfig(workspacePath)` | Load team configuration | Workspace root | Team config object |
| `validateOverride(override)` | Validate override file structure | Override file content | Validation result |
| `listExtensionPoints()` | Show what can be customized | None | Extension point catalog |

### Override Directory Structure

```
.kiro/overrides/data-engineering/
├── steering/              # Override steering rules
│   └── base-standards.md  # Override base standards
├── templates/             # Override templates
│   └── glue/
│       └── pyspark-job/   # Custom PySpark template
├── config/                # Override configurations
│   └── tagging-defaults.yaml  # Custom tag definitions
└── snippets/              # Additional snippets
    └── custom-logging.py  # Team-specific logging
```

### Layering Precedence

```
1. Power defaults (lowest priority)
2. Team config (.kiro/data-eng-team-config.yaml)
3. Project config (data-eng-config.yaml)
4. Override files (.kiro/overrides/data-engineering/)
   (highest priority — direct file replacement)
```
