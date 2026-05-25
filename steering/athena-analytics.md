# Amazon Athena Analytics — Steering Guide

## When This Applies

Load this guide when working with:
- Athena SQL query execution
- Named query management
- Workgroup configuration
- Data catalog operations
- Database and table discovery
- Query performance optimization

## Athena Best Practices

### Query Performance
- **Partition your data** — Use date/region/category partitions to reduce scan volume
- **Use columnar formats** — Parquet and ORC are 3-5x faster than CSV/JSON
- **Compress data** — Use Snappy (Parquet default) or ZSTD for better I/O
- **Use CTAS for materialization** — Create Table As Select for frequently-joined datasets
- **Avoid SELECT *** — Only query columns you need to reduce data scanned
- **Use LIMIT for exploration** — Add LIMIT when exploring data structure

### Cost Control
- **Workgroup query limits** — Set per-query and per-workgroup data scan limits
- **Partition pruning** — Always filter on partition columns in WHERE clause
- **Result reuse** — Enable query result caching in workgroup settings
- **Named queries** — Save optimized queries for reuse instead of ad-hoc rewrites
- **Monitor with CloudWatch** — Track `DataScannedInBytes` per workgroup

### Data Organization
- **Partition strategy**: `s3://bucket/table/year=2024/month=01/day=15/`
- **File size**: Target 128MB-512MB per file for optimal performance
- **File count**: Fewer large files > many small files (reduce S3 listing overhead)
- **Bucketing**: Use for frequently-joined columns to enable bucket joins

## Common Patterns

### Explore and Query Data
```
1. manage_aws_athena_data_catalogs (list-data-catalogs) — See available catalogs
2. manage_aws_athena_databases_and_tables (list-databases) — Browse databases
3. manage_aws_athena_databases_and_tables (list-table-metadata) — See tables
4. manage_aws_athena_databases_and_tables (get-table-metadata) — Get schema
5. manage_aws_athena_query_executions (start-query-execution) — Run SQL
6. manage_aws_athena_query_executions (get-query-execution) — Check status
7. manage_aws_athena_query_executions (get-query-results) — Get results
```

### Manage Saved Queries
```
1. manage_aws_athena_named_queries (list-named-queries) — See saved queries
2. manage_aws_athena_named_queries (create-named-query) — Save a new query
3. manage_aws_athena_named_queries (get-named-query) — Retrieve query SQL
4. manage_aws_athena_named_queries (update-named-query) — Modify saved query
```

### Set Up Workgroups for Cost Control
```
1. manage_aws_athena_workgroups (list-work-groups) — See existing groups
2. manage_aws_athena_workgroups (create-work-group) — Create with limits
3. manage_aws_athena_workgroups (update-work-group) — Adjust settings
4. manage_aws_athena_query_executions (start-query-execution) — Run in workgroup
```

### Configure Federated Queries
```
1. manage_aws_athena_data_catalogs (create-data-catalog) — Add external catalog
   - Type: LAMBDA (for custom connectors)
   - Type: HIVE (for external Hive metastore)
   - Type: FEDERATED (for cross-account)
2. manage_aws_athena_databases_and_tables (list-databases) — Verify access
3. manage_aws_athena_query_executions (start-query-execution) — Query federated data
```

## Workgroup Configuration

| Setting | Purpose | Recommended Value |
|---------|---------|-------------------|
| `BytesScannedCutoffPerQuery` | Max data per query | 10GB for dev, 1TB for prod |
| `RequesterPaysEnabled` | Cross-account billing | Enable for shared datasets |
| `ResultConfiguration.OutputLocation` | Query results S3 path | `s3://athena-results-{account}/` |
| `EnforceWorkGroupConfiguration` | Override client settings | Enable for governance |
| `PublishCloudWatchMetricsEnabled` | Usage monitoring | Always enable |
| `EngineVersion` | Query engine | `Athena engine version 3` |

## Query Optimization Tips

### Partition Pruning
```sql
-- Good: Filters on partition column
SELECT * FROM orders WHERE year = 2024 AND month = 6

-- Bad: Full table scan
SELECT * FROM orders WHERE order_date > '2024-06-01'
```

### Columnar Projection
```sql
-- Good: Only needed columns
SELECT order_id, customer_id, total FROM orders

-- Bad: All columns
SELECT * FROM orders
```

### Join Optimization
```sql
-- Good: Smaller table on the right
SELECT o.*, c.name 
FROM orders o JOIN customers c ON o.customer_id = c.id

-- Use approximate functions for large datasets
SELECT approx_distinct(user_id) FROM events
```

## Data Catalog Types

| Type | Use Case | Configuration |
|------|----------|---------------|
| GLUE | Default AWS Glue catalog | No additional config needed |
| LAMBDA | Custom data sources | Requires connector Lambda ARN |
| HIVE | External Hive metastore | Requires metastore URI |
| FEDERATED | Cross-account access | Requires catalog ARN |

## Troubleshooting

- **Query timeout**: Reduce data scanned with partitions/projections, increase timeout in workgroup
- **Access denied**: Check IAM permissions for S3 data location and Glue catalog
- **HIVE_METASTORE_ERROR**: Table metadata is stale — run `MSCK REPAIR TABLE` or re-crawl
- **GENERIC_INTERNAL_ERROR**: Usually malformed data — check file format matches table definition
- **Query queued**: Workgroup concurrency limit reached — increase limit or use different workgroup
- **Results too large**: Add LIMIT, use CTAS to materialize, or increase result size limit
