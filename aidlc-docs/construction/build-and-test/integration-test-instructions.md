# Integration Test Instructions — AWS Data Engineering Power

## Purpose
Validate that the Power works correctly when activated in Kiro:
- MCP server connects successfully
- Steering files load with correct inclusion rules
- Templates generate valid code when used by the AI agent
- Configuration templates produce valid YAML

## Test Scenarios

### Scenario 1: Power Activation
- **Description**: Verify Power activates and MCP server connects
- **Setup**: Install Power in Kiro
- **Test Steps**:
  1. Activate the AWS Data Engineering Power
  2. Verify MCP server starts (check process list)
  3. Verify POWER.md is accessible
  4. Verify steering files are loaded
- **Expected Results**: Power active, MCP tools available, steering loaded
- **Cleanup**: Deactivate Power

### Scenario 2: Steering File Loading
- **Description**: Verify steering files activate based on file patterns
- **Setup**: Power activated, create test files
- **Test Steps**:
  1. Create a file named `test_job.py` → verify `glue-patterns.md` activates
  2. Create a file named `test-stack.ts` → verify `cdk-patterns.md` activates
  3. Create a file named `README.md` → verify only `base-standards.md` is active
- **Expected Results**: Correct steering files activate per file pattern
- **Cleanup**: Delete test files

### Scenario 3: Wizard Flow
- **Description**: Verify interactive wizard generates valid configuration
- **Setup**: Power activated
- **Test Steps**:
  1. Request new data engineering project
  2. Answer wizard questions (project name, pipeline type, source, target)
  3. Verify `data-eng-config.yaml` is generated
  4. Verify generated config passes YAML validation
  5. Verify all required fields are populated
- **Expected Results**: Valid configuration file generated with correct values
- **Cleanup**: Delete generated project

### Scenario 4: Template Code Generation
- **Description**: Verify AI generates correct code guided by steering + templates
- **Setup**: Power activated, project scaffolded
- **Test Steps**:
  1. Request a new PySpark Glue job
  2. Verify generated code includes structured logging
  3. Verify generated code includes error handling
  4. Verify generated code includes performance patterns
  5. Verify generated CDK includes encryption and tagging
- **Expected Results**: Generated code follows all steering rules
- **Cleanup**: Delete generated files

### Scenario 5: MCP Tool Usage
- **Description**: Verify MCP tools are accessible and functional
- **Setup**: Power activated, AWS credentials configured
- **Test Steps**:
  1. Use MCP tool to list Glue databases
  2. Use MCP tool to describe a table schema
  3. Use MCP tool to check job status
- **Expected Results**: MCP tools return valid responses
- **Cleanup**: None (read-only operations)

## Setup Integration Test Environment

### Prerequisites
- Kiro IDE installed
- AWS credentials configured (for MCP tool tests)
- Python 3.10+ and Node.js 18+ installed

### Configuration
```bash
# Ensure uvx is available for MCP server
pip install uv

# Verify AWS credentials (for MCP tests only)
aws sts get-caller-identity
```

## Run Integration Tests

Integration tests are manual (Kiro IDE interaction) but can be partially automated:

```bash
# Validate Power structure
python scripts/validate-power-structure.py

# Validate steering file front-matter
python scripts/validate-steering-files.py

# Validate template completeness
python scripts/validate-templates.py
```

## Acceptance Criteria
- [ ] Power activates without errors
- [ ] MCP server connects successfully
- [ ] All 3 steering files load with correct patterns
- [ ] Wizard generates valid configuration
- [ ] Generated code follows steering rules
- [ ] All templates produce syntactically valid code
- [ ] Configuration templates parse correctly
