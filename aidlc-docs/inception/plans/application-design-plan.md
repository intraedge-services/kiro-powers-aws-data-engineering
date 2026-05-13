# Application Design Plan

## Overview
Design the component architecture for the **Kiro Power for AWS Data Engineering**. This Power is a package that includes MCP server configuration, documentation, steering files, and template libraries.

---

## Design Questions

Please answer the following questions by filling in the letter choice after the [Answer]: tag.

### Question 1: Power Package Organization
How should the Power's internal file structure be organized?

A) Flat — all files at root level (POWER.md, mcp-config, steering files together)
B) Categorized — grouped by type (docs/, steering/, templates/, config/)
C) Domain-grouped — organized by AWS service (glue/, step-functions/, s3/, etc.)
D) Hybrid — categorized at top level with domain grouping inside templates
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 2: Steering File Strategy
How should steering files be structured to guide code generation?

A) Single comprehensive steering file covering all data engineering patterns
B) Multiple focused steering files (one per concern: glue-patterns.md, cdk-patterns.md, testing-patterns.md, naming-conventions.md)
C) Layered — base steering file + optional domain-specific overlays that activate based on context
D) Hierarchical — master steering file that references sub-files based on what the user is building
X) Other (please describe after [Answer]: tag below)

[Answer]: C

---

### Question 3: Template Engine Approach
How should templates be structured for code generation?

A) Static templates — complete file templates with placeholder variables (e.g., {{project_name}})
B) Composable snippets — small reusable code blocks that get assembled based on selections
C) Reference implementations — full working examples that steering files guide the AI to adapt
D) Hybrid — reference implementations for complex patterns + composable snippets for common utilities
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 4: Wizard State Management
How should the interactive wizard track user selections?

A) Stateless — wizard questions are in POWER.md, AI remembers context from conversation
B) Configuration file — wizard generates a config file (e.g., data-eng-config.yaml) that drives scaffolding
C) Steering-driven — wizard answers modify which steering files are active
D) Both B and C — config file for project settings + steering activation for code standards
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 5: MCP Server Tool Usage
How should the Power leverage the awslabs MCP server tools?

A) Direct passthrough — Power just exposes the MCP tools, steering files guide usage
B) Orchestrated — POWER.md documents specific workflows that combine multiple MCP tools
C) Enhanced — Power adds custom steering that tells the AI when and how to use specific MCP tools
D) All of the above — passthrough access + documented workflows + steering guidance
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

### Question 6: Customization Mechanism
How should teams override/extend the Power's defaults?

A) Fork-based — teams fork the Power and modify directly
B) Override directory — teams place override files in a designated workspace directory (e.g., .kiro/overrides/)
C) Configuration layering — team config file extends/overrides Power defaults
D) Both B and C — override files for templates + config layering for settings
X) Other (please describe after [Answer]: tag below)

[Answer]: D

---

## Execution Plan

After questions are answered, design artifacts will be generated:

- [x] Step 1: Define Power component architecture based on Q1 organization
- [x] Step 2: Design steering file component structure based on Q2 strategy
- [x] Step 3: Design template library component based on Q3 approach
- [x] Step 4: Design wizard/configuration component based on Q4 state management
- [x] Step 5: Design MCP integration component based on Q5 usage pattern
- [x] Step 6: Design customization/extension component based on Q6 mechanism
- [x] Step 7: Define component dependencies and communication patterns
- [x] Step 8: Generate components.md
- [x] Step 9: Generate component-methods.md
- [x] Step 10: Generate services.md
- [x] Step 11: Generate component-dependency.md
- [x] Step 12: Generate consolidated application-design.md
