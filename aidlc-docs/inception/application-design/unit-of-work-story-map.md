# Unit of Work — Story Map

## Story Assignment Summary

| Unit | Stories Assigned | Story Count |
|---|---|---|
| Unit 1: MVP | US-01, US-02, US-04, US-05, US-06, US-09, US-10, US-14, US-16, US-21, US-22 | 11 |
| Unit 2: Standard | US-07, US-08, US-11, US-12, US-13, US-17, US-18, US-19, US-20, US-27, US-29 | 11 |
| Unit 3: Enterprise | US-03, US-15, US-23, US-24, US-25, US-26, US-28, US-30 | 8 |

**Total**: 30 stories assigned across 3 units (all stories covered)

---

## Unit 1: MVP — Story Details

| Story | Title | Rationale for Unit 1 |
|---|---|---|
| US-01 | Activate the Data Engineering Power | Core activation — foundation for everything |
| US-02 | Start Interactive Setup Wizard (Simple Mode) | Simple wizard is MVP scope |
| US-04 | Select Modular Components | Component selection drives scaffolding |
| US-05 | Generate PySpark Glue Job | Primary use case for Priya |
| US-06 | Generate Python Shell Job | Secondary Glue job type |
| US-09 | Generate CDK Stack for Glue Job | Infrastructure for Glue jobs |
| US-10 | Generate S3 Data Lake Structure | Data lake layers for Glue |
| US-14 | Apply Enterprise Tagging Standards | Tagging is part of base standards |
| US-16 | Generate Unit Tests | Basic testing for Glue jobs |
| US-21 | Generate Glue Data Catalog Definitions | Catalog is core to Glue experience |
| US-22 | Handle Schema Evolution | Schema patterns in job code |

**Epic Coverage**: Epic 1 (partial), Epic 2 (full), Epic 3 (partial), Epic 4 (partial), Epic 5 (partial), Epic 7 (full)

---

## Unit 2: Standard — Story Details

| Story | Title | Rationale for Unit 2 |
|---|---|---|
| US-07 | Generate Job with Data Quality Checks | Extended quality patterns |
| US-08 | Generate Job with Observability | CloudWatch metrics and alerting |
| US-11 | Generate Step Functions Orchestration | Pipeline orchestration |
| US-12 | Generate EventBridge Scheduling | Pipeline scheduling |
| US-13 | Generate Multi-Environment Configuration | Multi-env CDK patterns |
| US-17 | Generate Integration Tests | Docker-based integration testing |
| US-18 | Generate Data Quality Tests | DQ test infrastructure |
| US-19 | Generate Multi-Environment CI/CD Pipeline | Full CI/CD pipeline |
| US-20 | Generate Build and Package Configuration | Build tooling |
| US-27 | Integrate with Existing Data Pipelines | Pipeline integration patterns |
| US-29 | Integrate with Git Workflows | Git workflow integration |

**Epic Coverage**: Epic 2 (extended), Epic 3 (extended), Epic 5 (extended), Epic 6 (full), Epic 9 (partial)

---

## Unit 3: Enterprise — Story Details

| Story | Title | Rationale for Unit 3 |
|---|---|---|
| US-03 | Start Interactive Setup Wizard (Advanced Mode) | Full advanced wizard |
| US-15 | Customize Tagging Strategy | Team-specific tag customization |
| US-23 | Override Default Templates | Template override mechanism |
| US-24 | Add Custom Components | Custom component extension |
| US-25 | Share Team Configuration | Team config sharing |
| US-26 | Modify Standards and Governance Rules | Org-wide governance |
| US-28 | Integrate with Monitoring Systems | Monitoring integration |
| US-30 | Integrate with Lake Formation | Fine-grained access control |

**Epic Coverage**: Epic 1 (advanced), Epic 4 (extended), Epic 8 (full), Epic 9 (extended)

---

## Persona Coverage by Unit

| Persona | Unit 1 | Unit 2 | Unit 3 |
|---|---|---|---|
| Priya (Data Engineer) | Primary focus (8 stories) | Strong coverage (8 stories) | Minimal (1 story) |
| Marcus (Team Lead) | Secondary (5 stories) | Strong (7 stories) | Primary focus (6 stories) |
| Jordan (Platform Engineer) | Minimal (2 stories) | Secondary (3 stories) | Primary focus (5 stories) |

**Validation**: 
- Priya (primary persona) gets full value from Unit 1 alone ✓
- Marcus gets increasing value through Unit 2 ✓
- Jordan's governance needs are addressed in Unit 3 ✓

---

## Epic Coverage by Unit

| Epic | Unit 1 | Unit 2 | Unit 3 |
|---|---|---|---|
| Epic 1: Activation & Wizard | US-01, US-02, US-04 | — | US-03 |
| Epic 2: Glue Job Generation | US-05, US-06 | US-07, US-08 | — |
| Epic 3: Infrastructure (CDK) | US-09, US-10 | US-11, US-12, US-13 | — |
| Epic 4: Tagging & Governance | US-14 | — | US-15 |
| Epic 5: Testing | US-16 | US-17, US-18 | — |
| Epic 6: CI/CD | — | US-19, US-20 | — |
| Epic 7: Data Catalog & Schema | US-21, US-22 | — | — |
| Epic 8: Team Customization | — | — | US-23, US-24, US-25, US-26 |
| Epic 9: Integration | — | US-27, US-29 | US-28, US-30 |

---

## Validation Checklist

- [x] All 30 stories assigned to a unit
- [x] No story assigned to multiple units
- [x] Unit dependencies respected (no Unit 2 story depends on Unit 3 artifact)
- [x] Primary persona (Priya) fully served by Unit 1
- [x] Each unit is independently valuable when delivered
- [x] MVP (Unit 1) matches Q5 answer: POWER.md + MCP + all base steering + Glue templates + CDK Glue stack
