---
inclusion: fileMatch
fileMatchPattern: "**/glue/**,**/*_job.py,**/*_etl.py"
---

# Glue Job Patterns — AWS Data Engineering

These rules activate when working on Glue job files.

## Job Structure

### Rule: PySpark job lifecycle
Every PySpark job MUST follow this structure:
```python
import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from pyspark.context import SparkContext

def main():
    # 1. INITIALIZE
    args = parse_arguments(sys.argv)
    logger = initialize_logger(args)
    sc = SparkContext()
    glue_context = GlueContext(sc)
    spark = glue_context.spark_session
    
    try:
        # 2. EXECUTE
        source_df = read_source(glue_context, args)
        validated_df = validate_schema(source_df, expected_schema)
        transformed_df = transform(validated_df)  # Business logic
        check_data_quality(transformed_df)
        write_target(glue_context, transformed_df, args)
        
        # 3. FINALIZE
        commit_bookmark(glue_context)
        emit_success_metrics(args, record_count)
        logger.info("Job completed successfully", records_processed=count)
        
    except Exception as e:
        handle_error(e, logger, args)
        raise
    finally:
        cleanup_resources(sc)

if __name__ == "__main__":
    main()
```

### Rule: Python Shell job lifecycle
```python
import sys
import boto3
from awsglue.utils import getResolvedOptions

def main():
    args = parse_arguments(sys.argv)
    logger = initialize_logger(args)
    session = boto3.Session(region_name=args.get('region', 'us-east-1'))
    
    try:
        result = execute_operation(session, args)
        emit_success_metrics(args)
        logger.info("Job completed", result=result)
    except Exception as e:
        handle_error(e, logger, args)
        raise

if __name__ == "__main__":
    main()
```

---

## Performance Optimization

### Rule: Always apply pushdown predicates
When reading from JDBC or Catalog sources:
```python
# CORRECT - pushdown predicate
df = glue_context.create_dynamic_frame.from_catalog(
    database="my_db",
    table_name="orders",
    push_down_predicate="year=2024 and month=05"
)

# WRONG - filter after full load
df = glue_context.create_dynamic_frame.from_catalog(database="my_db", table_name="orders")
df = df.filter(lambda r: r["year"] == 2024)
```

### Rule: Partition pruning for S3
```python
# CORRECT - read only needed partitions
df = spark.read.parquet("s3://bucket/silver/orders/year=2024/month=05/")

# WRONG - read all then filter
df = spark.read.parquet("s3://bucket/silver/orders/")
df = df.filter(col("year") == 2024)
```

### Rule: Broadcast joins for small tables
```python
from pyspark.sql.functions import broadcast

# When dimension table < 100MB, use broadcast
result = large_df.join(broadcast(small_dimension_df), "key")
```

### Rule: Column projection early
```python
# CORRECT - select needed columns immediately
df = spark.read.parquet(path).select("id", "name", "amount", "date")

# WRONG - carry all columns through pipeline
df = spark.read.parquet(path)  # 50 columns
# ... many transformations later ...
result = df.select("id", "name", "amount")  # only needed 3
```

### Rule: Write optimization
```python
# Repartition before write to control file count
df.repartition(target_partitions).write.parquet(output_path)

# Coalesce for small outputs (avoid many tiny files)
small_df.coalesce(1).write.parquet(output_path)
```

---

## Bookmark Management

### Rule: Smart bookmark defaults
- Incremental ETL jobs: bookmark ENABLED (default)
- Full refresh jobs: bookmark DISABLED
- Aggregation jobs: bookmark DISABLED
- Override via `--bookmark-mode` argument: enabled, disabled, pause

### Rule: Bookmark commit pattern
```python
# Commit bookmark ONLY after successful write
write_target(df, target_path)
job.commit()  # Bookmark advances only on success
```

---

## Argument Parsing

### Rule: Hybrid argument pattern
```python
# Essential args via getResolvedOptions
args = getResolvedOptions(sys.argv, [
    'JOB_NAME',
    'source_type',
    'target_path',
    'environment',
])

# Optional: extended config from S3 for complex jobs
if '--config_path' in sys.argv:
    config = load_config_from_s3(args['config_path'])
```

---

## Schema Evolution

### Rule: Handle schema changes gracefully
```python
def validate_schema(df, expected_schema):
    """Validate DataFrame schema against expected definition."""
    actual_columns = set(df.columns)
    expected_columns = set(expected_schema.fieldNames())
    
    # New columns (additive) - OK, log and continue
    new_cols = actual_columns - expected_columns
    if new_cols:
        logger.info("New columns detected", new_columns=list(new_cols))
    
    # Missing required columns - FAIL
    missing_required = expected_columns - actual_columns
    if missing_required:
        raise DataError(f"Missing required columns: {missing_required}")
    
    return df
```

---

## Data Quality

### Rule: Include DQ checks in pipeline
```python
from data_quality.dq_checker import DataQualityChecker

dq = DataQualityChecker(logger, metrics)
results = []
results.append(dq.check_nulls(df, required_columns))
results.append(dq.check_uniqueness(df, key_columns))

if not dq.evaluate_results(results, threshold=0.01):
    raise DataError("Data quality checks failed")
```

---

## Anti-Patterns (NEVER DO)

- NEVER use `collect()` on large DataFrames
- NEVER use Python UDFs when Spark built-in functions exist
- NEVER read entire dataset when only a partition is needed
- NEVER use `count()` just to check if DataFrame is empty (use `head(1)`)
- NEVER hardcode S3 paths — use configuration
- NEVER use `print()` for logging — use StructuredLogger
- NEVER catch exceptions silently (`except: pass`)
