# Component Dependencies

## Dependency Matrix

| Component | Depends On | Depended By | Communication Pattern |
|---|---|---|---|
| C1: Power Core | None (root) | C2, C3, C4, C5, C6 | Configuration provision |
| C2: Steering Engine | C1, C5, C6 | C3, C4 | Context-aware rule loading |
| C3: Template Library | C1, C2, C5 | C4 | Template resolution |
| C4: Interactive Wizard | C1, C2, C3, C5 | None (user-facing) | Orchestration |
| C5: Configuration System | C1 | C2, C3, C4, C6 | Settings provision |
| C6: Customization Layer | C1, C5 | C2, C3 | Override injection |

---

## Dependency Diagram

```
+--------+
|   C1   |  Power Core (root - no dependencies)
| (Core) |
+--------+
    |
    +------------------+------------------+
    |                  |                  |
    v                  v                  v
+--------+        +--------+        +--------+
|   C5   |        |   C2   |        |   C6   |
|(Config) |<------|(Steer) |<------|(Custom) |
+--------+        +--------+        +--------+
    |                  |                  |
    |                  v                  |
    |             +--------+             |
    +------------>|   C3   |<------------+
                  |(Templ) |
                  +--------+
                       |
                       v
                  +--------+
                  |   C4   |
                  | (Wiz)  |
                  +--------+
```

**Legend**:
- Arrows point from dependency to dependent (A → B means B depends on A)
- C1 is the root — all components depend on it for metadata and MCP config
- C5 is the settings hub — most components read configuration from it
- C6 injects overrides into C2 and C3

---

## Communication Patterns

### Pattern 1: File-Based Communication (Primary)
Most component interactions happen through the file system:
- Steering files are loaded by Kiro's steering system based on front-matter rules
- Templates are read by the AI agent when guided by steering files
- Configuration files are read at various points during generation

```
C2 (Steering) --[file inclusion rules]--> Kiro IDE --[loads into context]--> AI Agent
C3 (Templates) --[referenced in steering]--> AI Agent --[adapts and generates]--> User's project
C5 (Config) --[read by steering/templates]--> Generation context
```

### Pattern 2: Configuration Layering
Configuration merges happen conceptually (not at runtime):
```
C1 defaults → C5 schema → C6 team overrides → Project config
```

### Pattern 3: Context-Aware Activation
Steering overlays activate based on file patterns:
```
User opens/creates file → Kiro matches fileMatchPattern → Overlay steering loads → AI follows rules
```

---

## Data Flow

### Flow 1: Initial Scaffolding
```
User Request
  → POWER.md (C1) documents wizard flow
  → Wizard questions (C4) collect selections
  → Configuration (C5) generated as data-eng-config.yaml
  → Steering overlays (C2) determined by selections
  → Templates (C3) resolved with configuration
  → AI generates project files guided by steering
  → Project created in workspace
```

### Flow 2: Ongoing Development
```
User creates/edits file
  → File pattern matched by Kiro steering system
  → Overlay steering (C2) loaded into context
  → Project config (C5) available in context
  → Team overrides (C6) applied if present
  → AI generates/modifies code following all active rules
  → MCP tools available for AWS operations
```

### Flow 3: Team Customization
```
Team lead creates override files
  → .kiro/overrides/data-engineering/ populated
  → .kiro/data-eng-team-config.yaml created
  → Next Power activation detects overrides (C6)
  → Overrides merged with defaults
  → Team members get customized experience
```

---

## Coupling Analysis

| Relationship | Coupling Level | Justification |
|---|---|---|
| C1 ↔ C2 | Low | C2 reads config from C1 files, no runtime dependency |
| C1 ↔ C5 | Low | C5 defines schema, C1 provides defaults |
| C2 ↔ C3 | Low | Steering references templates by path, no tight binding |
| C2 ↔ C5 | Low | Steering reads config values, no bidirectional dependency |
| C2 ↔ C6 | Low | Overrides replace steering files, same interface |
| C3 ↔ C5 | Low | Templates use config for variable substitution |
| C4 ↔ C3 | Medium | Wizard must know available templates to offer choices |
| C4 ↔ C5 | Medium | Wizard generates config, must know schema |
| C5 ↔ C6 | Low | Layering is conceptual, same file format |

**Overall**: Low coupling architecture. Components communicate through files and conventions rather than runtime APIs. This is appropriate for a Kiro Power which is essentially a static package of documentation, steering files, and templates.
