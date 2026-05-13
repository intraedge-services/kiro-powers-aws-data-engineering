# Unit of Work Plan

## Overview
Decompose the **Kiro Power for AWS Data Engineering** into manageable units of work for structured code generation. Based on the application design (6 components, 5 services), we need to determine how to group these into development units.

---

## Planning Questions

Please answer the following questions by filling in the letter choice after the [Answer]: tag.

### Question 1: Unit Granularity
How should the Power be decomposed into units of work?

A) Single unit — the entire Power is one unit (all components built together sequentially)
B) By component type — 3 units: Core (C1+C5), Content (C2+C3), Experience (C4+C6)
C) By delivery priority — 3 units: MVP (core + basic Glue), Standard (full templates + testing), Enterprise (customization + CI/CD)
D) By component — 4 units: Core Package (C1), Steering + Templates (C2+C3), Wizard + Config (C4+C5), Customization (C6)
X) Other (please describe after [Answer]: tag below)

[Answer]: C

---

### Question 2: Development Sequence
In what order should units be built?

A) Foundation first — Core package → Steering → Templates → Wizard → Customization
B) User journey first — Wizard → Core → Templates → Steering → Customization
C) Value delivery first — Templates (most value) → Steering (quality) → Core (packaging) → Wizard → Customization
D) Parallel where possible — Core + Steering in parallel, then Templates, then Wizard + Customization
X) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 3: Template Scope per Unit
If templates are in their own unit, how should they be grouped?

A) All templates in one unit (reference implementations + snippets together)
B) Split by domain — Glue templates unit + CDK templates unit + Testing/CI templates unit
C) Split by type — Reference implementations unit + Snippets unit
D) Progressive — Core templates first (Glue + CDK basics), then extended templates (testing, CI/CD, observability)
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 4: Steering File Grouping
Should steering files be developed as part of the template unit or separately?

A) Together with templates — steering and templates are tightly coupled, develop as one unit
B) Separate — steering files are independent guidance, develop before templates
C) Base steering separate, domain overlays with their templates — base-standards.md first, then glue-patterns.md with Glue templates
D) All steering first as a unit, then all templates reference the steering
X) Other (please describe after [Answer]: tag below)

[Answer]: C

---

### Question 5: MVP Definition
What constitutes the minimum viable Power (first usable delivery)?

A) POWER.md + MCP config + base steering only (documentation and guidance, no templates)
B) POWER.md + MCP config + base steering + one Glue PySpark template (minimal but functional)
C) POWER.md + MCP config + all steering + Glue templates + CDK Glue stack (complete Glue experience)
D) Full wizard + all Glue + CDK + testing templates (complete for primary persona Priya)
X) Other (please describe after [Answer]: tag below)

[Answer]: C

---

## Execution Plan

After questions are answered, unit artifacts will be generated:

- [x] Step 1: Define unit boundaries based on Q1 granularity
- [x] Step 2: Establish unit sequence based on Q2 development order
- [x] Step 3: Assign template scope per Q3 grouping
- [x] Step 4: Assign steering files per Q4 grouping
- [x] Step 5: Define MVP scope per Q5 definition
- [x] Step 6: Generate unit-of-work.md with unit definitions
- [x] Step 7: Generate unit-of-work-dependency.md with dependency matrix
- [x] Step 8: Generate unit-of-work-story-map.md mapping stories to units
- [x] Step 9: Document code organization strategy
- [x] Step 10: Validate all stories are assigned to units
