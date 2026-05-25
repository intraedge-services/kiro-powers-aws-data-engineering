# AWS Glue Data Catalog — Steering Guide

## When This Applies

Load this guide when working with:
- Glue databases, tables, or partitions
- Data discovery and crawlers
- Schema management and metadata
- Data source connections
- Classifiers and data formats

## Data Catalog Best Practices

### Database Organization
- Use a naming convention: `{environment}_{domain}_{purpose}` (e.g., `prod_sales_raw`, `dev_analytics_curated`)
- Separate raw, curated, and aggregated data into different databases
- Use descriptions to document business context and ownership

### Table Design
- Always define partition keys for large datasets (date, region, etc.)
- Use columnar formats (Parquet, ORC, Iceberg) for analytics workloads
- Include SerDe information for proper data parsing
- Document column descriptions for data governance

### Crawler Configuration
- Set appropriate schedules — don't over-crawl (costs money, creates noise)
- Use inclusion/exclusion patterns to target specific S3 paths
- Configure classifiers before crawlers for custom formats
- Use crawler metrics to monitor discovery health
- Set `SchemaChangePolicy` to LOG for production, UPDATE for development

### Connection Management
- Test connections after creation to verify connectivity
- Use secrets manager for credential rotation
- Document connection purposes in descriptions
- Group related connections by domain

## Common Patterns

### Explore Existing Catalog
```
1. manage_aws_glue_databases (list-databases) — See all databases
2. manage_aws_glue_tables (list-tables) — Browse tables in a database
3. manage_aws_glue_tables (get-table) — Get full schema details
4. manage_aws_glue_partitions (list-partitions) — Check partition structure
```

### Set Up Automated Discovery
```
1. manage_aws_glue_classifiers (create-classifier) — Define custom formats
2. manage_aws_glue_crawlers (create-crawler) — Configure crawler with S3 targets
3. manage_aws_glue_crawler_management (start-crawler-schedule) — Enable scheduling
4. manage_aws_glue_crawlers (start-crawler) — Run initial crawl
5. manage_aws_glue_crawler_management (get-crawler-metrics) — Monitor results
```

### Connect External Data Sources
```
1. manage_aws_glue_connection_types (list-connection-types) — See available types
2. manage_aws_glue_connection_types (describe-connection-type) — Get properties needed
3. manage_aws_glue_connections (create-connection) — Create the connection
4. manage_aws_glue_connections (test-connection) — Verify connectivity
5. manage_aws_glue_connection_metadata (list-entities) — Browse available entities
6. manage_aws_glue_connection_metadata (describe-entity) — Get entity schema
```

## Naming Conventions

| Resource | Pattern | Example |
|----------|---------|---------|
| Database | `{env}_{domain}_{layer}` | `prod_sales_raw` |
| Table | `{entity}_{version}` | `orders_v2` |
| Crawler | `{domain}-{source}-crawler` | `sales-s3-crawler` |
| Connection | `{type}-{system}-{env}` | `jdbc-postgres-prod` |
| Classifier | `{format}-{domain}` | `csv-financial` |

## Troubleshooting

- **Crawler finds no tables**: Check S3 path permissions, verify data exists, check exclusion patterns
- **Schema mismatch**: Review classifier order (custom classifiers run before built-in), check SerDe configuration
- **Connection test fails**: Verify VPC/subnet configuration, security group rules, and credential validity
- **Partition not detected**: Ensure partition path follows Hive-style (`key=value/`) or configure custom partition patterns
