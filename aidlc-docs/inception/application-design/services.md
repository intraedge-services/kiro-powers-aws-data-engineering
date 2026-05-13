# Services

## Service Overview

The Power operates as a package consumed by the Kiro IDE. "Services" in this context represent the orchestration patterns and workflows that coordinate the components.

---

## S1: Power Activation Service

**Purpose**: Orchestrates the Power startup sequence when a user activates it.

**Responsibilities**:
- Initialize MCP server connection
- Load base steering files into agent context
- Make POWER.md documentation available
- Verify MCP server health

**Orchestration Flow**:
```
User activates Power
  → Load package.json (metadata)
  → Start MCP server (awslabs/aws-data-engineering-mcp-server)
  → Load base steering (steering/base-standards.md)
  → Present POWER.md documentation
  → Power ready for use
```

**Interactions**:
- C1 (Power Core) → provides metadata and config
- C2 (Steering Engine) → loads base steering
- MCP Server → starts and connects

---

## S2: Project Scaffolding Service

**Purpose**: Orchestrates the end-to-end project creation flow from wizard to generated code.

**Responsibilities**:
- Coordinate wizard flow (simple → advanced)
- Generate project configuration
- Activate appropriate steering overlays
- Drive template resolution and file generation
- Apply tagging and naming standards

**Orchestration Flow**:
```
User requests new project
  → C4 (Wizard) starts interactive flow
  → User answers questions (simple or advanced)
  → C4 generates data-eng-config.yaml
  → C4 determines steering overlays to activate
  → C5 (Config) validates configuration
  → C3 (Templates) resolves templates with config
  → C2 (Steering) guides AI to generate code
  → Project structure created in workspace
```

**Interactions**:
- C4 (Wizard) → collects user input
- C5 (Config) → validates and merges settings
- C3 (Templates) → provides source material
- C2 (Steering) → guides generation quality

---

## S3: Code Generation Guidance Service

**Purpose**: Orchestrates how the AI generates code during ongoing development (after initial scaffolding).

**Responsibilities**:
- Detect current file context (what the user is working on)
- Activate appropriate steering overlays based on file patterns
- Guide AI to use relevant MCP tools
- Ensure generated code follows project configuration
- Apply data quality, observability, and security patterns

**Orchestration Flow**:
```
User works on a file (e.g., new Glue job)
  → C2 (Steering) detects file pattern match
  → Appropriate overlay loaded (e.g., glue-patterns.md)
  → C5 (Config) provides project settings
  → C6 (Customization) checks for overrides
  → AI generates code following steering + templates + config
  → MCP tools available for AWS-specific operations
```

**Interactions**:
- C2 (Steering) → context-aware rule activation
- C5 (Config) → project settings
- C6 (Customization) → team overrides
- MCP Server → AWS data engineering tools

---

## S4: Customization Management Service

**Purpose**: Orchestrates how teams customize and extend the Power.

**Responsibilities**:
- Detect override files in workspace
- Merge team configuration with Power defaults
- Validate customizations
- Ensure overrides don't break core functionality
- Document available extension points

**Orchestration Flow**:
```
Power activates in workspace with overrides
  → C6 (Customization) scans .kiro/overrides/data-engineering/
  → C6 detects team config (.kiro/data-eng-team-config.yaml)
  → C5 (Config) merges layers (Power < team < project)
  → C6 validates overrides
  → Customized Power ready for use
  → Steering files reflect merged configuration
```

**Interactions**:
- C6 (Customization) → override detection and validation
- C5 (Config) → configuration merging
- C2 (Steering) → applies customized rules

---

## S5: MCP Tool Orchestration Service

**Purpose**: Guides effective use of the awslabs/aws-data-engineering-mcp-server tools.

**Responsibilities**:
- Document available MCP tools and their use cases
- Provide workflow recipes that combine multiple tools
- Guide AI on tool selection based on user intent
- Ensure tool usage follows best practices

**Orchestration Flow**:
```
User asks to perform AWS data engineering task
  → POWER.md provides workflow documentation
  → C2 (Steering) mcp-tool-guidance.md activates
  → AI selects appropriate MCP tool(s)
  → Tool executes via MCP server
  → Results returned to user
```

**Interactions**:
- C1 (Power Core) → MCP server connection
- C2 (Steering) → tool usage guidance
- POWER.md → workflow documentation
- MCP Server → tool execution

---

## Service Interaction Diagram

```
+-----------------------------------------------------------+
|                    Kiro IDE                                |
+-----------------------------------------------------------+
         |                    |                    |
         v                    v                    v
+----------------+  +------------------+  +----------------+
| S1: Activation |  | S2: Scaffolding  |  | S3: Code Gen   |
|   Service      |  |    Service       |  |   Guidance     |
+----------------+  +------------------+  +----------------+
         |                    |                    |
         v                    v                    v
+-----------------------------------------------------------+
|              Component Layer                               |
|  +------+  +------+  +------+  +------+  +------+  +---+ |
|  |  C1  |  |  C2  |  |  C3  |  |  C4  |  |  C5  |  |C6 | |
|  | Core |  |Steer |  |Templ |  | Wiz  |  |Config|  |Cus| |
|  +------+  +------+  +------+  +------+  +------+  +---+ |
+-----------------------------------------------------------+
         |
         v
+-----------------------------------------------------------+
|         awslabs/aws-data-engineering-mcp-server            |
+-----------------------------------------------------------+
```
