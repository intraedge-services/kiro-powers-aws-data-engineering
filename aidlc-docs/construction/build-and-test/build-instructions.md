# Build Instructions — AWS Data Engineering Power

## Prerequisites
- **Node.js**: 18+ (for CDK template validation)
- **Python**: 3.10+ (for Glue job template validation)
- **pip**: Latest (for Python dependencies)
- **npm**: Latest (for CDK dependencies)
- **uvx**: Latest (for MCP server testing)

## Build Steps

### 1. Validate Power Package Structure
```bash
# Verify required files exist
ls package.json mcp.json POWER.md README.md
ls steering/base-standards.md steering/glue-patterns.md steering/cdk-patterns.md
ls templates/reference/glue/pyspark-job/src/main_job.py
ls templates/reference/glue/python-shell-job/src/main_job.py
ls templates/config/data-eng-config.template.yaml
```

### 2. Validate Steering File Front-Matter
```bash
# Check that steering files have valid front-matter
head -5 steering/base-standards.md    # Should show inclusion: always
head -5 steering/glue-patterns.md     # Should show inclusion: fileMatch
head -5 steering/cdk-patterns.md      # Should show inclusion: fileMatch
```

### 3. Install Python Dependencies (for template validation)
```bash
cd templates/reference/glue/pyspark-job
pip install -r requirements.txt
cd ../../../..
```

### 4. Validate Python Syntax
```bash
# Check all Python files for syntax errors
python -m py_compile templates/reference/glue/pyspark-job/src/main_job.py
python -m py_compile templates/reference/glue/pyspark-job/src/transformations.py
python -m py_compile templates/reference/glue/python-shell-job/src/main_job.py
python -m py_compile templates/snippets/logging/structured_logger.py
python -m py_compile templates/snippets/error-handling/base_error_handler.py
python -m py_compile templates/snippets/error-handling/retry_handler.py
python -m py_compile templates/snippets/config/config_loader.py
python -m py_compile templates/snippets/observability/metrics_emitter.py
```

### 5. Lint Python Code
```bash
# Run ruff on all Python templates
ruff check templates/ --select E,F,I,N,W
```

### 6. Validate YAML Configuration
```bash
# Check YAML syntax
python -c "import yaml; yaml.safe_load(open('templates/config/data-eng-config.template.yaml'))"
python -c "import yaml; yaml.safe_load(open('templates/config/tagging-defaults.yaml'))"
```

### 7. Validate MCP Server Connectivity (optional)
```bash
# Test that MCP server can start
uvx awslabs.aws-data-engineering-mcp-server@latest --help
```

## Build Artifacts
- No compiled artifacts (Power is static content)
- Validation confirms all files are syntactically correct
- Steering files have valid front-matter
- Configuration templates parse correctly

## Troubleshooting

### Python syntax errors
- **Cause**: Template has invalid Python syntax
- **Solution**: Run `python -m py_compile <file>` to identify the error, fix syntax

### YAML parse errors
- **Cause**: Invalid YAML in configuration templates
- **Solution**: Check for tab characters (use spaces only), validate indentation

### MCP server won't start
- **Cause**: uvx not installed or network issues
- **Solution**: Install uv (`pip install uv`), check internet connectivity
