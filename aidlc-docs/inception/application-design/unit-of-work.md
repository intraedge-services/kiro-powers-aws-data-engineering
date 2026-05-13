# Units of Work

## Decomposition Strategy
**Approach**: By delivery priority (3 units)
**Sequence**: Foundation first
**Template Grouping**: Progressive (core first, then extended)
**Steering Grouping**: Base steering separate, domain overlays with their templates

---

## Unit 1: MVP — Core + Glue Experience

**Priority**: Critical (first delivery)
**Goal**: Complete, usable Power for the primary persona (Priya) building Glue jobs

### Scope
This unit delivers a fully functional Power that a data engineer can activate and immediately use to scaffold and build production-ready Glue jobs with CDK infrastructure.

### Components Included
| Component | Scope in This Unit |
|---|---|
| C1: Power Core | Complete — package.json, POWER.md, mcp.json |
| C2: Steering Engine | Base steering (base-standards.md) + Glue overlay (glue-patterns.md) + CDK overlay (cdk-patterns.md) |
| C3: Template Library | Glue templates (PySpark + Python Shell) + CDK Glue stack + S3 data lake + Glue Data Catalog + snippets (logging, error-handling, config) |
| C4: Interactive Wizard | Simple mode wizard (3-4 questions) in POWER.md |
| C5: Configuration System | data-eng-config.yaml schema + tagging defaults + environment config |
| C6: Customization Layer | Not included in MVP |

### Deliverables
```
kiro-powers-aws-data-engineering/
├── package.json
├── POWER.md (with simple wizard flow)
├── mcp.json
├── steering/
│   ├── base-standards.md
│   ├── glue-patterns.md
│   └── cdk-patterns.md
├── templates/
│   ├── reference/
│   │   ├── glue/
│   │   │   ├── pyspark-job/
│   │   │   └── python-shell-job/
│   │   └── cdk/
│   │       ├── glue-stack/
│   │       ├── s3-datalake/
│   │       └── catalog/
│   ├── snippets/
│   │   ├── logging/
│   │   ├── error-handling/
│   │   └── config/
│   └── config/
│       ├── data-eng-config.template.yaml
│       ├── tagging-defaults.yaml
│       └── environments.yaml
└── README.md
```

### Acceptance Criteria
- Power activates successfully with MCP server connected
- Base steering loads automatically and guides all code generation
- Glue/CDK overlays activate when working on relevant files
- PySpark job template generates production-ready code with logging, error handling, type hints
- Python Shell job template generates with proper patterns
- CDK stack generates with encryption, tagging, least-privilege IAM
- Simple wizard collects project info and generates data-eng-config.yaml
- All generated code follows security baseline rules

---

## Unit 2: Standard — Testing + Orchestration + CI/CD

**Priority**: High (second delivery)
**Goal**: Complete the development lifecycle with testing, orchestration, and deployment

### Scope
This unit extends the MVP with testing infrastructure, Step Functions orchestration, EventBridge scheduling, CI/CD pipelines, and observability patterns.

### Components Included
| Component | Scope in This Unit |
|---|---|
| C2: Steering Engine | Testing overlay (testing-patterns.md) + CI/CD overlay (cicd-patterns.md) |
| C3: Template Library | Step Functions + EventBridge CDK templates + testing templates + CI/CD templates + data quality snippets + observability snippets |
| C4: Interactive Wizard | Advanced mode additions (testing, CI/CD, orchestration questions) |
| C5: Configuration System | CI/CD config section + testing config section |

### Deliverables (additions to Unit 1)
```
steering/
├── testing-patterns.md          (NEW)
└── cicd-patterns.md             (NEW)

templates/
├── reference/
│   ├── cdk/
│   │   ├── step-functions/      (NEW)
│   │   └── eventbridge/         (NEW)
│   ├── testing/                 (NEW)
│   │   ├── unit-tests/
│   │   ├── integration-tests/
│   │   └── data-quality-tests/
│   └── cicd/                    (NEW)
│       ├── github-actions/
│       └── codepipeline/
├── snippets/
│   ├── data-quality/            (NEW)
│   └── observability/           (NEW)

POWER.md                         (UPDATED — advanced wizard questions)
data-eng-config.template.yaml    (UPDATED — testing + CI/CD sections)
```

### Acceptance Criteria
- Testing steering activates when working in test files
- CI/CD steering activates when working on pipeline files
- Step Functions CDK template generates with retry logic and error handling
- EventBridge template generates with proper scheduling
- Unit test template generates with mocked Spark context
- Integration test template generates with Docker Compose for Glue libs
- Data quality test template generates with schema/null/uniqueness checks
- CI/CD pipeline template generates multi-environment flow (dev → staging → prod)
- Advanced wizard questions extend simple mode for testing/CI/CD/orchestration
- Observability snippets emit CloudWatch metrics and configure alarms

---

## Unit 3: Enterprise — Customization + Advanced Features

**Priority**: Medium (third delivery)
**Goal**: Enable team leads and platform engineers to customize and govern the Power

### Scope
This unit adds the full customization layer, MCP tool guidance, Lake Formation patterns, Redshift/Athena integration, and team sharing capabilities.

### Components Included
| Component | Scope in This Unit |
|---|---|
| C2: Steering Engine | MCP tool guidance (mcp-tool-guidance.md) |
| C3: Template Library | Athena + Redshift + Lake Formation templates + team config template |
| C4: Interactive Wizard | Full advanced mode completion |
| C5: Configuration System | Team config layering |
| C6: Customization Layer | Complete — override directory, team config, validation |

### Deliverables (additions to Unit 2)
```
steering/
└── mcp-tool-guidance.md         (NEW)

templates/
├── reference/
│   └── cdk/
│       ├── athena/              (NEW)
│       ├── redshift/            (NEW)
│       └── lake-formation/      (NEW)
└── config/
    └── team-config.template.yaml (NEW)

POWER.md                         (UPDATED — customization docs, full wizard, MCP workflows)
```

### Acceptance Criteria
- Override directory mechanism works (.kiro/overrides/data-engineering/)
- Team config layering works (Power < team < project precedence)
- MCP tool guidance steering provides intelligent tool selection advice
- Lake Formation template generates with fine-grained permissions
- Athena/Redshift templates generate with proper integration patterns
- Team config template allows teams to define their standards
- POWER.md documents all customization extension points
- Platform engineer can define org-wide standards that teams inherit

---

## Code Organization Strategy (Greenfield)

```
kiro-powers-aws-data-engineering/     # Repository root
├── package.json                      # Power metadata (name, version, keywords, mcpServers)
├── POWER.md                          # Main documentation + wizard flow
├── mcp.json                          # MCP server configuration
├── README.md                         # Repository documentation
├── steering/                         # All steering files
│   ├── base-standards.md             # inclusion: always
│   ├── glue-patterns.md              # inclusion: fileMatch
│   ├── cdk-patterns.md               # inclusion: fileMatch
│   ├── testing-patterns.md           # inclusion: fileMatch
│   ├── cicd-patterns.md              # inclusion: fileMatch
│   └── mcp-tool-guidance.md          # inclusion: manual
├── templates/                        # All templates
│   ├── reference/                    # Full working examples
│   │   ├── glue/                     # Glue job references
│   │   ├── cdk/                      # CDK stack references
│   │   ├── testing/                  # Test infrastructure
│   │   └── cicd/                     # CI/CD pipelines
│   ├── snippets/                     # Composable code blocks
│   │   ├── logging/
│   │   ├── error-handling/
│   │   ├── data-quality/
│   │   ├── observability/
│   │   └── config/
│   └── config/                       # Configuration templates
│       ├── data-eng-config.template.yaml
│       ├── tagging-defaults.yaml
│       ├── environments.yaml
│       └── team-config.template.yaml
└── aidlc-docs/                       # AI-DLC documentation (not part of Power)
```
