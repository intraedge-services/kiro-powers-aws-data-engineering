# Unit of Work Dependencies

## Dependency Matrix

| Unit | Depends On | Depended By | Dependency Type |
|---|---|---|---|
| Unit 1: MVP | None (foundation) | Unit 2, Unit 3 | Structural foundation |
| Unit 2: Standard | Unit 1 | Unit 3 | Extends templates + steering |
| Unit 3: Enterprise | Unit 1, Unit 2 | None | Adds customization layer |

---

## Dependency Diagram

```
+-------------------+
|   Unit 1: MVP     |  (No dependencies - foundation)
| Core + Glue Exp.  |
+-------------------+
         |
         | (extends)
         v
+-------------------+
| Unit 2: Standard  |  (Depends on Unit 1)
| Test + Orch + CI  |
+-------------------+
         |
         | (extends)
         v
+-------------------+
| Unit 3: Enterprise|  (Depends on Unit 1 + Unit 2)
| Custom + Advanced |
+-------------------+
```

---

## Detailed Dependencies

### Unit 1 → Unit 2 Dependencies
| Unit 2 Artifact | Depends on Unit 1 Artifact | Reason |
|---|---|---|
| testing-patterns.md | base-standards.md | Testing steering extends base logging/error patterns |
| cicd-patterns.md | cdk-patterns.md | CI/CD references CDK deployment patterns |
| Step Functions template | Glue stack template | Orchestrates Glue jobs defined in Unit 1 |
| EventBridge template | Step Functions / Glue stack | Schedules pipelines from Unit 1 |
| Integration tests | PySpark job template | Tests validate Unit 1 job patterns |
| Data quality snippets | Logging snippets | DQ checks use structured logging from Unit 1 |
| Advanced wizard | Simple wizard (POWER.md) | Extends the wizard flow defined in Unit 1 |

### Unit 2 → Unit 3 Dependencies
| Unit 3 Artifact | Depends on Unit 2 Artifact | Reason |
|---|---|---|
| Lake Formation template | Glue Data Catalog (Unit 1) + testing patterns (Unit 2) | Permissions reference catalog tables, tests validate access |
| Athena/Redshift templates | S3 data lake (Unit 1) + CI/CD (Unit 2) | Query data in S3, deploy via CI/CD |
| Team config | data-eng-config.yaml (Unit 1) | Team config extends project config schema |
| Override mechanism | All steering + templates (Unit 1 + 2) | Overrides replace existing files |
| MCP tool guidance | All other steering files (Unit 1 + 2) | References patterns from other steering files |

---

## Build Sequence

```
Phase 1: Unit 1 (MVP)
  ├── package.json + mcp.json
  ├── POWER.md (simple wizard)
  ├── base-standards.md
  ├── glue-patterns.md + cdk-patterns.md
  ├── Glue templates (PySpark + Shell)
  ├── CDK templates (Glue stack + S3 + Catalog)
  ├── Core snippets (logging + error-handling + config)
  └── Configuration templates

Phase 2: Unit 2 (Standard)
  ├── testing-patterns.md + cicd-patterns.md
  ├── Step Functions + EventBridge CDK templates
  ├── Testing templates (unit + integration + DQ)
  ├── CI/CD templates (GitHub Actions + CodePipeline)
  ├── Extended snippets (data-quality + observability)
  └── POWER.md updates (advanced wizard)

Phase 3: Unit 3 (Enterprise)
  ├── mcp-tool-guidance.md
  ├── Athena + Redshift + Lake Formation templates
  ├── Team config template
  ├── Override mechanism documentation
  └── POWER.md updates (customization docs + full wizard)
```

---

## Integration Points Between Units

| Integration Point | Units Involved | Coordination Needed |
|---|---|---|
| POWER.md | All units | Each unit adds sections; must maintain document coherence |
| data-eng-config.yaml schema | Unit 1 (base), Unit 2 (extends), Unit 3 (extends) | Schema must be backward-compatible across units |
| Steering file cross-references | All units | Later steering files may reference patterns from earlier ones |
| Template inter-dependencies | All units | CDK stacks may reference resources from other stacks |
| Snippet reuse | All units | Later templates reuse snippets from Unit 1 |

---

## Risk Mitigation

| Risk | Mitigation |
|---|---|
| Unit 2 changes require Unit 1 modifications | Design Unit 1 with extension points; use additive patterns |
| POWER.md becomes unwieldy across units | Use clear section structure; each unit owns specific sections |
| Config schema breaks between units | Use additive-only schema changes; never remove fields |
| Steering files conflict across units | Clear file-match patterns prevent overlap; base-standards.md is authoritative |
