# NFR Requirements — Unit 1: MVP

## Context
These NFRs apply to the **generated output** of the Power (user's data engineering projects), not the Power package itself. The Power is a static package; its "runtime" is the AI agent using it to generate code.

---

## NFR-01: Performance (Generated Glue Jobs)

### Level: Highly Optimized

All generated PySpark jobs MUST include performance optimization patterns:

| Optimization | Implementation | When Applied |
|---|---|---|
| Pushdown predicates | Filter at source (JDBC/Catalog) before loading into Spark | Always for JDBC/Catalog sources |
| Partition pruning | Read only required partitions from S3 | Always for partitioned sources |
| Broadcast joins | Use broadcast hint for small dimension tables (<100MB) | When joining with small tables |
| DPU right-sizing | Include comments with DPU guidance based on data volume | Always (as documentation) |
| Memory management | Persist/unpersist DataFrames appropriately, avoid collect() | Always |
| Shuffle optimization | Repartition before writes, coalesce for small outputs | Always for write operations |
| Columnar reads | Select only needed columns early in pipeline | Always |
| Caching strategy | Cache reused DataFrames, document when to cache | When DataFrame used >1 time |

### Performance Documentation Requirements
- Each generated job includes inline comments explaining performance choices
- DPU sizing guidance based on data volume estimates
- Performance anti-patterns documented in steering files (what NOT to do)

---

## NFR-02: Reliability (Generated Code)

### Level: All Patterns, Configurable Per Job

Reliability patterns are included in generated code with configurability based on job criticality:

| Pattern | Critical Jobs | Standard Jobs | Low-Priority Jobs |
|---|---|---|---|
| Categorized error handling | ✓ | ✓ | ✓ |
| Retry with exponential backoff | ✓ | ✓ | ✓ |
| Circuit breaker (external calls) | ✓ | ✓ | — |
| Dead letter queue (failed records) | ✓ | — | — |
| Partial success support | ✓ | — | — |
| Automatic recovery/restart | ✓ | — | — |
| Health check endpoints | ✓ | — | — |

### Criticality Configuration
```yaml
# In data-eng-config.yaml per job
jobs:
  customer-etl:
    criticality: critical    # All patterns enabled
  daily-report:
    criticality: standard    # Core patterns only
  ad-hoc-analysis:
    criticality: low         # Basic error handling only
```

### Reliability Metrics
- Job success rate target: >99.5% for critical, >99% for standard
- Mean time to recovery: <5 minutes for critical jobs
- Data loss tolerance: Zero for critical, configurable threshold for standard

---

## NFR-03: Security (Beyond Baseline)

### Level: Advanced

In addition to the security baseline (SECURITY-01 through SECURITY-15), generated code includes:

| Security Pattern | Implementation | Scope |
|---|---|---|
| VPC configuration | CDK constructs for Glue VPC connections | When accessing private resources |
| Security groups | Restrictive SG templates for Glue connections | When VPC is configured |
| KMS key management | Customer-managed KMS keys for S3/Glue encryption | Configurable (default: AWS-managed) |
| Data masking | PII masking utilities in shared library | When processing sensitive data |
| Audit logging | CloudTrail integration + custom audit events | Always for data access |
| Compliance tagging | DataClassification + RetentionPolicy tags | Always (enterprise tagging) |

### Data Classification Patterns
| Classification | Encryption | Access Control | Masking | Audit |
|---|---|---|---|---|
| Public | SSE-S3 | Standard IAM | None | Basic |
| Internal | SSE-S3 | Team-scoped IAM | None | Standard |
| Confidential | KMS (CMK) | Role-specific IAM | PII fields | Full |
| Restricted | KMS (CMK) + VPC | Individual-scoped | All sensitive | Full + alerts |

### Security Snippets Provided
- `snippets/security/kms-encryption.py` — KMS key usage patterns
- `snippets/security/data-masking.py` — PII masking utilities
- `snippets/security/audit-logging.py` — Audit event emission
- `snippets/security/vpc-connection.ts` — CDK VPC connection construct

---

## NFR-04: Observability (Generated Code)

### Level: Standard

Generated code includes logs, custom metrics, and a basic dashboard:

| Component | Implementation | Included In |
|---|---|---|
| Structured logging | JSON format with mandatory fields | All jobs (always) |
| Custom CloudWatch metrics | Records processed, duration, errors | All jobs (always) |
| Basic dashboard | Job health overview (success/fail/duration) | CDK stack (per project) |
| Job failure alerts | SNS notification on job failure | CDK stack (per project) |

### Metrics Emitted
| Metric Name | Unit | Dimensions | Emitted When |
|---|---|---|---|
| RecordsProcessed | Count | JobName, Environment | Job completion |
| JobDuration | Seconds | JobName, Environment | Job completion |
| ErrorCount | Count | JobName, ErrorType, Environment | On error |
| DataQualityScore | Percent | JobName, CheckType | After DQ checks |

### Dashboard Widgets
- Job execution timeline (success/failure over time)
- Records processed trend
- Average job duration
- Error rate by job
- Active alarms summary

### Alerting Rules
| Alert | Condition | Severity | Action |
|---|---|---|---|
| Job Failed | Job state = FAILED | High | SNS notification |
| Job Timeout | Duration > configured timeout | Medium | SNS notification |
| High Error Rate | ErrorCount > threshold in 5min | High | SNS notification |

---

## NFR-05: Documentation Quality

### Level: Comprehensive

| Artifact | Content | Location |
|---|---|---|
| POWER.md | Full usage guide, wizard flow, MCP tool docs, examples | Power root |
| Template READMEs | What each template provides, how to customize | Per template directory |
| Inline comments | Explain WHY, not WHAT; performance notes; security notes | All generated code |
| Architecture Decision Records | Key design decisions with rationale | POWER.md appendix |
| Troubleshooting guide | Common issues, error messages, solutions | POWER.md section |
| Usage examples | Complete worked examples for common scenarios | POWER.md section |

### Code Comment Standards
- Every function: docstring with purpose, args, returns, raises
- Performance-critical sections: explain optimization choice
- Security-relevant sections: reference SECURITY rule
- Configuration points: explain what's configurable and defaults

---

## NFR-06: Maintainability (Power Package)

### Level: Layered

The Power's own templates and steering files follow a layered architecture:

| Layer | Purpose | Example |
|---|---|---|
| Base | Core patterns shared across all templates | `snippets/logging/base-logger.py` |
| Domain | Service-specific patterns | `reference/glue/pyspark-job/` |
| Environment | Environment-specific overlays | `config/environments.yaml` |
| Customization | Extension hooks for team overrides | `.kiro/overrides/data-engineering/` |

### Maintainability Requirements
- **Single source of truth**: Each pattern defined once, referenced everywhere
- **Clear interfaces**: Templates have documented inputs/outputs
- **Version compatibility**: Templates work with Glue 4.0+, CDK v2
- **Update safety**: Power updates don't break existing user projects
- **Testing**: Each template has a validation test (correct syntax, required patterns present)

### Template Quality Criteria
- No hardcoded values (all configurable via data-eng-config.yaml)
- No circular dependencies between templates
- Each template independently understandable (self-contained README)
- Consistent code style across all templates (enforced by steering)
