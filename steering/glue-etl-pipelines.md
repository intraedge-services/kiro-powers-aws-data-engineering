# AWS Glue ETL Pipelines — Steering Guide

## When This Applies

Load this guide when working with:
- Glue ETL jobs (PySpark or Python Shell)
- Job creation, configuration, and execution
- Interactive Sessions for development
- Workflow orchestration and triggers
- Script development and deployment

## ETL Job Best Practices

### Job Configuration
- Use **Glue 4.0** runtime for latest Spark 3.3+ features and performance
- Set `--enable-metrics` for CloudWatch monitoring
- Configure `--enable-continuous-cloudwatch-log` for debugging
- Use job bookmarks for incremental processing
- Set appropriate `MaxRetries` (typically 1-2 for production)
- Configure `Timeout` to prevent runaway jobs

### Script Development Workflow
1. **Develop interactively** — Use Glue Interactive Sessions for rapid iteration
2. **Test with sample data** — Validate logic on a subset before full runs
3. **Upload to S3** — Store production scripts in a versioned S3 location
4. **Create the job** — Reference the S3 script location
5. **Monitor execution** — Check job runs and CloudWatch logs

### PySpark Patterns
- Use DynamicFrames for schema flexibility, convert to DataFrames for complex transformations
- Apply pushdown predicates for partition pruning at source
- Use `ResolveChoice` to handle schema ambiguities
- Enable auto-scaling with `--enable-auto-scaling` for variable workloads
- Set `--conf spark.sql.adaptive.enabled=true` for adaptive query execution

### Python Shell Jobs
- Use for lightweight tasks: API calls, notifications, small file processing
- Max 1 DPU allocation
- Good for orchestration logic between Spark jobs

## Common Patterns

### Create and Run an ETL Job
```
1. upload_to_s3 — Upload your PySpark script to S3
2. create_data_processing_role (service: glue) — Create IAM role if needed
3. manage_aws_glue_jobs (create-job) — Create the job with script location
4. manage_aws_glue_jobs (start-job-run) — Execute the job
5. manage_aws_glue_jobs (get-job-run) — Monitor execution status
6. manage_aws_glue_jobs (get-job-runs) — View run history
```

### Interactive Development
```
1. manage_aws_glue_sessions (create-session) — Start a Spark/Ray session
2. manage_aws_glue_statements (run-statement) — Execute code interactively
3. manage_aws_glue_statements (get-statement) — Check statement results
4. [iterate on code...]
5. upload_to_s3 — Upload final script
6. manage_aws_glue_sessions (stop-session) — Clean up session
```

### Orchestrate Multi-Job Pipeline
```
1. manage_aws_glue_workflows (create-workflow) — Define the workflow
2. manage_aws_glue_triggers (create-trigger) — Add triggers between jobs
   - Use SCHEDULED for time-based execution
   - Use CONDITIONAL for dependency-based execution
   - Use ON_DEMAND for manual triggering
3. manage_aws_glue_workflows (start-workflow-run) — Execute the pipeline
4. manage_aws_glue_workflows (get-workflow) — Monitor progress
```

### Manage Job Bookmarks
```
1. manage_aws_glue_jobs (get-job-bookmark) — Check bookmark state
2. manage_aws_glue_jobs (reset-job-bookmark) — Reset for reprocessing
```

## Job Parameters Reference

| Parameter | Purpose | Recommended Value |
|-----------|---------|-------------------|
| `--job-language` | Script language | `python` |
| `--job-bookmark-option` | Incremental processing | `job-bookmark-enable` |
| `--enable-metrics` | CloudWatch metrics | Always enable |
| `--enable-auto-scaling` | Dynamic DPU allocation | Enable for variable loads |
| `--TempDir` | Temporary storage | `s3://{bucket}/tmp/` |
| `--additional-python-modules` | Extra pip packages | Comma-separated list |
| `NumberOfWorkers` | Cluster size | Start with 10, scale based on data |
| `WorkerType` | Instance type | `G.1X` (standard), `G.2X` (memory-intensive) |

## Workflow Trigger Types

| Type | Use Case | Example |
|------|----------|---------|
| SCHEDULED | Regular intervals | Daily at 2 AM UTC |
| CONDITIONAL | After job completes | Run transform after extract succeeds |
| ON_DEMAND | Manual execution | Ad-hoc reprocessing |
| EVENT | S3 event-driven | New file arrives in bucket |

## Troubleshooting

- **Job timeout**: Increase `Timeout`, check for data skew, enable auto-scaling
- **Out of memory**: Upgrade `WorkerType` to G.2X, increase `NumberOfWorkers`, check for cartesian joins
- **Bookmark not advancing**: Verify source supports bookmarks, check transformation filter logic
- **Script not found**: Verify S3 path in job definition, check IAM role has S3 read access
- **Session creation fails**: Check IAM role trust policy includes `glue.amazonaws.com`, verify VPC configuration
