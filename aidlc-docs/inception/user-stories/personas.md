# User Personas

## Persona 1: Data Engineer (Primary)

| Attribute | Description |
|---|---|
| **Name** | Priya — The Data Engineer |
| **Role** | Data Engineer / Senior Data Engineer |
| **Experience** | 2-5 years in data engineering, familiar with PySpark and AWS |
| **Goals** | Build production-ready Glue jobs quickly without reinventing patterns; follow best practices without memorizing them |
| **Frustrations** | Boilerplate setup for every new job; inconsistent patterns across projects; forgetting to add logging/error handling; manual infrastructure setup |
| **Technical Skills** | PySpark, Python, SQL, basic AWS (S3, Glue, Athena); learning CDK |
| **Workflow** | Receives data pipeline requirements → scaffolds project → writes transformation logic → tests locally → deploys via CI/CD |
| **Success Metric** | Time from requirement to deployed pipeline reduced by 70% |

### Key Behaviors
- Wants to start coding business logic immediately, not infrastructure
- Prefers opinionated defaults with ability to override
- Values clear documentation and examples
- Works on 2-5 pipelines simultaneously
- Needs quick iteration cycles (scaffold → test → refine)

---

## Persona 2: Team Lead

| Attribute | Description |
|---|---|
| **Name** | Marcus — The Team Lead |
| **Role** | Senior Data Engineer / Tech Lead |
| **Experience** | 5-8 years, manages 3-8 data engineers |
| **Goals** | Establish consistent standards across team; reduce code review friction; ensure governance compliance; onboard new engineers quickly |
| **Frustrations** | Every engineer writes Glue jobs differently; tagging is inconsistent; no shared libraries; code reviews catch the same issues repeatedly |
| **Technical Skills** | Deep PySpark/Python, AWS architecture, CDK, CI/CD design |
| **Workflow** | Defines team standards → configures Power for team → reviews generated code → customizes templates → shares with team |
| **Success Metric** | Code review rejection rate reduced by 50%; new engineer onboarding time cut in half |

### Key Behaviors
- Configures the Power once, team uses it many times
- Customizes templates to match team conventions
- Adds team-specific tags and naming conventions
- Creates shared libraries that all team jobs can use
- Monitors compliance across team projects

---

## Persona 3: Platform Engineer

| Attribute | Description |
|---|---|
| **Name** | Jordan — The Platform Engineer |
| **Role** | Platform Engineer / Data Platform Architect |
| **Experience** | 7-12 years, designs self-service data platforms |
| **Goals** | Provide self-service data engineering capabilities; enforce governance at scale; standardize across multiple teams; reduce operational burden |
| **Frustrations** | Teams bypass standards; no visibility into what's deployed; inconsistent security postures; manual provisioning requests |
| **Technical Skills** | AWS architecture, CDK/CloudFormation, Lake Formation, security, networking, multi-account strategies |
| **Workflow** | Designs platform standards → configures Power as organizational template → defines governance rules → monitors compliance → iterates on standards |
| **Success Metric** | Self-service adoption rate >80%; security incidents from data pipelines reduced to zero |

### Key Behaviors
- Defines organization-wide standards and guardrails
- Configures Lake Formation permissions and data classification
- Sets up multi-environment deployment patterns
- Integrates with existing monitoring and alerting systems
- Provides golden paths that teams can follow

---

## Persona Interaction Map

```
+--------------------------------------------------+
|                                                  |
|   Jordan (Platform)                              |
|   Defines org standards, governance              |
|        |                                         |
|        v                                         |
|   Marcus (Team Lead)                             |
|   Customizes for team, adds team standards       |
|        |                                         |
|        v                                         |
|   Priya (Data Engineer)                          |
|   Uses Power daily to scaffold and build jobs    |
|                                                  |
+--------------------------------------------------+
```

Each persona builds on the previous level's configuration:
- Platform engineer sets the foundation (security, governance, tagging)
- Team lead customizes for their team (naming, shared libs, templates)
- Data engineer uses the configured Power to build pipelines quickly
