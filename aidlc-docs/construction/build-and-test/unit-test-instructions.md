# Unit Test Execution — AWS Data Engineering Power

## Overview
Unit tests validate that template code is correct and follows expected patterns.
Tests run with mocked dependencies (no AWS access required).

## Run Unit Tests

### 1. PySpark Job Template Tests
```bash
cd templates/reference/glue/pyspark-job
pip install -r requirements.txt
pytest tests/ -v -m unit
```

**Expected Results:**
- 6+ tests pass (transformations, deduplication, null handling, type casting, metadata, column projection)
- Execution time: < 30 seconds
- No external dependencies required

### 2. Python Shell Job Template Tests
```bash
cd templates/reference/glue/python-shell-job
pip install -r requirements.txt
pytest tests/ -v
```

**Expected Results:**
- 3+ tests pass (operation execution, secrets loading, empty secrets)
- Execution time: < 5 seconds

### 3. Snippet Tests
```bash
# Run all snippet tests
pytest templates/snippets/ -v --ignore=templates/snippets/*/README.md
```

**Expected Results:**
- Structured Logger: 5+ tests (initialization, JSON format, redaction, levels, context)
- Error Handler: 5+ tests (categorization, transient detection, infrastructure detection)
- Retry Handler: 4+ tests (success, retry on transient, fail on permanent, max retries)
- Config Loader: 3+ tests (required args, optional args, S3 config)
- Metrics Emitter: 3+ tests (emit, batch, flush)

### 4. Run All Tests Together
```bash
# From workspace root
pytest templates/ -v --tb=short
```

## Test Coverage

**Target Coverage**: 80%+ for core logic

```bash
pytest templates/ --cov=templates --cov-report=term-missing
```

## Fix Failing Tests

If tests fail:
1. Review pytest output for the specific assertion failure
2. Check if the test expectation matches the implementation
3. Fix either the test (if expectation is wrong) or the code (if behavior is wrong)
4. Rerun the specific test: `pytest tests/test_file.py::TestClass::test_method -v`
5. Rerun all tests to confirm no regressions
