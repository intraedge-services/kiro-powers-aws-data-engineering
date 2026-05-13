---
inclusion: fileMatch
fileMatchPattern: "**/tests/**,**/test_*.py,**/*_test.py,**/conftest.py"
---

# Testing Patterns — AWS Data Engineering

These rules activate when working on test files.

## Test Organization

### Rule: Use pytest markers for test categories
```python
@pytest.mark.unit          # Fast, no external deps, mocked Spark
@pytest.mark.integration   # Requires Docker (Glue libs), slower
@pytest.mark.dq            # Data quality validation tests
```

### Rule: Test file naming
- Unit tests: `tests/unit/test_{module}.py`
- Integration tests: `tests/integration/test_{scenario}.py`
- DQ tests: `tests/data-quality/test_{table}_quality.py`

---

## Unit Test Rules

### Rule: Mock SparkSession for unit tests
```python
# CORRECT — use local Spark with minimal config
@pytest.fixture(scope="session")
def spark():
    return SparkSession.builder.master("local[1]").appName("test").getOrCreate()

# WRONG — connect to real cluster
spark = SparkSession.builder.master("yarn").getOrCreate()
```

### Rule: Test naming convention
```python
def test_{function}_{scenario}_{expected_result}():
    """Descriptive docstring explaining what is tested."""
```

### Rule: Use fixtures for test data
- Define sample DataFrames in `conftest.py`
- Keep test data small (5-10 rows max)
- Include edge cases (nulls, duplicates, empty)

---

## Integration Test Rules

### Rule: Use Docker Compose for Glue environment
```yaml
# docker-compose.test.yml
services:
  glue:
    image: amazon/aws-glue-libs:glue_libs_4.0.0_image_01
    volumes:
      - ./src:/home/glue_user/workspace/src
      - ./tests:/home/glue_user/workspace/tests
```

### Rule: Integration tests must be idempotent
- Create test data in setup
- Clean up in teardown
- Never depend on external state
- Use unique prefixes for test resources

---

## Data Quality Test Rules

### Rule: DQ tests validate output data
```python
@pytest.mark.dq
def test_no_nulls_in_required_fields(target_df):
    """Required fields must not contain null values."""
    for col in REQUIRED_COLUMNS:
        null_count = target_df.filter(F.col(col).isNull()).count()
        assert null_count == 0, f"Column {col} has {null_count} nulls"
```

### Rule: DQ tests are configurable via YAML
- Define checks in `data-quality-config.yaml`
- Tests read config and execute dynamically
- Thresholds are configurable (not hardcoded)

---

## Anti-Patterns (NEVER DO)

- NEVER skip tests to make CI pass
- NEVER use `sleep()` in tests (use polling/retries with timeout)
- NEVER hardcode AWS credentials in test fixtures
- NEVER test implementation details (test behavior)
- NEVER create tests that depend on execution order
