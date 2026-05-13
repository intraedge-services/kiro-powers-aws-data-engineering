---
inclusion: manual
---

# MCP Tool Guidance — AWS Data Engineering

Load this steering file when you need guidance on using the AWS Data Engineering MCP tools effectively.

## When to Use MCP Tools

### Use MCP tools for:
- Querying Glue Data Catalog (databases, tables, schemas)
- Checking Glue job run status and history
- Managing crawlers
- Exploring existing data infrastructure
- Getting real-time information about AWS resources

### Do NOT use MCP tools for:
- Creating infrastructure (use CDK instead)
- Modifying job code (edit files directly)
- Deploying changes (use CI/CD pipeline)

## Tool Selection Guide

| User Intent | Recommended Tool | Example |
|---|---|---|
| "Show me tables in database X" | list_tables / get_table | Query catalog |
| "What's the schema of table Y?" | get_table | Get column definitions |
| "Did my job succeed?" | get_job_runs | Check recent executions |
| "Create a crawler for new data" | create_crawler | Set up discovery |
| "What databases exist?" | list_databases | Explore catalog |

## Best Practices

### Rule: Always specify database context
When querying tables, always specify the database name to avoid ambiguity.

### Rule: Use job run history for debugging
When a user reports a job failure, check `get_job_runs` first to see error messages and timing.

### Rule: Validate before creating
Before creating crawlers or other resources, check if they already exist to avoid duplicates.

## Workflow Recipes

### Recipe: Investigate Job Failure
1. Get recent job runs: `get_job_runs(job_name, max_results=5)`
2. Find the failed run and check error message
3. Check CloudWatch logs for detailed stack trace
4. Suggest fix based on error category

### Recipe: Explore New Data Source
1. List databases: `list_databases()`
2. List tables in relevant database: `list_tables(database_name)`
3. Get schema: `get_table(database_name, table_name)`
4. Suggest appropriate ETL approach based on schema

### Recipe: Set Up New Table Discovery
1. Verify S3 path exists and has data
2. Create crawler targeting the S3 path
3. Run crawler to populate catalog
4. Verify table was created with correct schema
