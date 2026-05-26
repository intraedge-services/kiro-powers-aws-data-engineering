---
name: "aws-data-engineering"
displayName: "AWS Data Engineering & Processing"
description: "Build and manage data pipelines with AWS Glue, Amazon EMR, and Amazon Athena. Discover data, orchestrate ETL jobs, manage Spark clusters, run SQL analytics, and troubleshoot data processing workflows through natural language."
keywords: ["glue", "emr", "athena", "etl", "data catalog", "spark", "pyspark", "data pipeline", "data engineering", "crawler", "data lake", "data processing", "emr serverless", "hive", "parquet", "iceberg", "s3", "data warehouse", "sql", "big data"]
author: "AWS Community"
---

# AWS Data Engineering & Processing Power

## Overview

This power gives you comprehensive data engineering capabilities across AWS Glue, Amazon EMR (EC2 and Serverless), and Amazon Athena. It enables natural language interaction with your data processing infrastructure — from discovering and cataloging data through building ETL pipelines to running analytics queries.

### What You Can Do

- **Data Discovery & Cataloging** — Explore databases, tables, partitions, and schemas in the Glue Data Catalog
- **ETL Pipeline Development** — Create, manage, and monitor Glue ETL jobs with PySpark or Python Shell
- **Interactive Development** — Use Glue Interactive Sessions for iterative Spark/Ray development
- **Crawler Management** — Configure automated data discovery and schema detection
- **Workflow Orchestration** — Build complex ETL workflows with triggers and dependencies
- **Big Data Processing** — Provision and manage EMR clusters, submit Spark/Hadoop steps
- **Serverless Processing** — Run EMR Serverless applications without managing infrastructure
- **SQL Analytics** — Execute Athena queries, manage workgroups, and explore query results
- **Connection Management** — Configure data source connections (JDBC, SaaS, etc.)
- **IAM & Security** — Create roles, manage policies, and configure encryption for data services
- **S3 Operations** — Upload scripts, analyze bucket usage for data processing

## Onboarding

### Prerequisites

- **Python 3.10+** installed
- **uv package manager** installed (`pip install uv` or see [installation guide](https://docs.astral.sh/uv/getting-started/installation/))
- **AWS CLI** configured with credentials (`aws configure`)

### AWS Credentials Setup

This power uses your existing AWS credentials automatically via the standard credential resolution chain. No credentials are stored in the power itself.

**How it works**: The MCP server uses boto3 which resolves credentials in this order:
1. Environment variables (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`)
2. Named profile from `AWS_PROFILE` environment variable
3. Default profile in `~/.aws/credentials`
4. IAM instance role (EC2/ECS/Lambda)

**Setup options** (choose one):

Option A — Default profile:
```bash
aws configure
# Enter your Access Key, Secret Key, region, and output format
```

Option B — Named profile:
```bash
aws configure --profile my-data-eng-profile
# Then set before using: export AWS_PROFILE=my-data-eng-profile
```

Option C — SSO/Identity Center:
```bash
aws configure sso --profile my-sso-profile
aws sso login --profile my-sso-profile
export AWS_PROFILE=my-sso-profile
```

**Verify your credentials work:**
```bash
aws sts get-caller-identity
```

**Set your region** (if not in your AWS config):
```bash
export AWS_REGION=us-east-1
```

Step 2: Ensure IAM permissions

For **read-only** operations (default mode), attach this policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "glue:Get*",
        "glue:List*",
        "glue:Search*",
        "glue:DescribeConnectionType",
        "glue:ListConnectionTypes",
        "glue:ListEntities",
        "glue:DescribeEntity",
        "emr:Describe*",
        "emr:List*",
        "emr:GetManagedScalingPolicy",
        "athena:Get*",
        "athena:List*",
        "athena:BatchGet*",
        "cloudwatch:GetMetricData",
        "logs:DescribeLogGroups",
        "logs:DescribeLogStreams",
        "sts:GetCallerIdentity"
      ],
      "Resource": "*"
    }
  ]
}
```

For **write operations** (when `--allow-write` is enabled), additionally attach:
- `AWSGlueServiceRole` managed policy
- EMR and Athena write permissions as needed

**Note**: The power's `mcp.json` does not hardcode any profile or region. It relies entirely on your local AWS environment. If you need to override the region for this power specifically, you can edit the `env` section in `~/.kiro/settings/mcp.json` after installation to add `"AWS_REGION": "your-region"` or `"AWS_PROFILE": "your-profile"`.

### Security Modes

The server operates in three security tiers:

| Mode | Flag | Capabilities |
|------|------|-------------|
| Read-only (default) | None | Browse catalogs, list jobs, describe clusters, view metadata |
| Write-enabled | `--allow-write` | Create/update/delete resources (jobs, crawlers, clusters, queries) |
| Sensitive data access | `--allow-sensitive-data-access` | View query results, connection passwords, job run outputs |

**Recommendation**: Start with read-only mode. Enable `--allow-write` only when you need to create or modify resources.

## When to Load Steering Files

- Working with Glue Data Catalog, databases, tables, or crawlers → `glue-data-catalog.md`
- Building ETL jobs, workflows, or interactive sessions → `glue-etl-pipelines.md`
- Managing EMR clusters, steps, or EMR Serverless applications → `emr-processing.md`
- Running Athena queries or managing workgroups → `athena-analytics.md`

## Data Engineering Workflows

### Workflow 1: Data Discovery & Cataloging

Use this workflow to explore existing data assets and set up automated discovery.

```
1. List databases in the Glue Data Catalog
2. Explore tables and their schemas
3. Set up crawlers for automated schema detection
4. Configure connections to external data sources
5. Validate data quality through entity previews
```

**Tools to use:**
- `manage_aws_glue_databases` — List, create, or manage databases
- `manage_aws_glue_tables` — Explore table schemas and metadata
- `manage_aws_glue_crawlers` — Configure automated data discovery
- `manage_aws_glue_connections` — Set up data source connections
- `manage_aws_glue_connection_metadata` — Preview entity data from connections

### Workflow 2: ETL Pipeline Development

Use this workflow to build data transformation pipelines.

```
1. Design your transformation logic
2. Create a Glue ETL job with PySpark script
3. Upload the script to S3
4. Configure job parameters and scheduling
5. Run and monitor the job
6. Set up workflows for orchestration
```

**Tools to use:**
- `manage_aws_glue_jobs` — Create, configure, and run ETL jobs
- `upload_to_s3` — Upload PySpark scripts to S3
- `manage_aws_glue_workflows` — Orchestrate multi-step ETL activities
- `manage_aws_glue_triggers` — Schedule or event-trigger job execution
- `manage_aws_glue_sessions` — Interactive development with Spark/Ray
- `manage_aws_glue_statements` — Execute code in interactive sessions

### Workflow 3: Big Data Processing with EMR

Use this workflow for large-scale Spark, Hadoop, or Hive workloads.

```
1. Create an EMR cluster with appropriate instance types
2. Configure security and applications (Spark, Hive, Presto)
3. Submit processing steps
4. Monitor step execution
5. Scale or terminate the cluster
```

**Tools to use:**
- `manage_aws_emr_clusters` — Create, configure, and manage clusters
- `manage_aws_emr_ec2_instances` — Manage instance fleets and groups
- `manage_aws_emr_ec2_steps` — Submit and monitor processing steps
- `create_data_processing_role` — Create IAM roles for EMR

### Workflow 4: Serverless Data Processing

Use this workflow for on-demand processing without cluster management.

```
1. Create an EMR Serverless application
2. Start the application
3. Submit job runs with your Spark/Hive scripts
4. Monitor job execution
5. Stop the application when done
```

**Tools to use:**
- `manage_aws_emr_serverless_applications` — Manage serverless applications
- `manage_aws_emr_serverless_job_runs` — Submit and monitor job runs
- `upload_to_s3` — Upload processing scripts
- `create_data_processing_role` — Create IAM roles for EMR Serverless

### Workflow 5: SQL Analytics with Athena

Use this workflow for ad-hoc SQL queries against your data lake.

```
1. Explore available data catalogs and databases
2. Discover table schemas
3. Execute SQL queries
4. Retrieve and analyze results
5. Save frequently-used queries as named queries
```

**Tools to use:**
- `manage_aws_athena_databases_and_tables` — Explore schemas
- `manage_aws_athena_query_executions` — Run and monitor SQL queries
- `manage_aws_athena_named_queries` — Save reusable queries
- `manage_aws_athena_workgroups` — Manage execution environments
- `manage_aws_athena_data_catalogs` — Configure data sources

### Workflow 6: IAM & Infrastructure Setup

Use this workflow to set up permissions and infrastructure for data processing.

```
1. Create IAM roles for Glue/EMR/Athena
2. Attach appropriate policies
3. Configure security settings (encryption, resource policies)
4. Set up S3 buckets for scripts and data
```

**Tools to use:**
- `create_data_processing_role` — Create service-specific IAM roles
- `get_policies_for_role` — Review existing role permissions
- `get_roles_for_service` — Find roles for a specific service
- `add_inline_policy` — Add custom permissions
- `manage_aws_glue_security_configurations` — Configure encryption
- `manage_aws_glue_encryption` — Manage catalog encryption
- `list_s3_buckets` — Find data processing buckets
- `analyze_s3_usage_for_data_processing` — Analyze bucket usage patterns

## MCP Server

This power uses the `awslabs.aws-dataprocessing-mcp-server` which provides the following tool categories:

### Glue Data Catalog Tools
- `manage_aws_glue_databases` — CRUD operations on Glue databases
- `manage_aws_glue_tables` — CRUD operations on Glue tables with search
- `manage_aws_glue_partitions` — Manage table partitions
- `manage_aws_glue_connections` — Manage data source connections
- `manage_aws_glue_catalog` — Manage Glue catalogs
- `manage_aws_glue_connection_types` — Discover available connection types
- `manage_aws_glue_connection_metadata` — Explore entities and preview data

### Glue ETL Tools
- `manage_aws_glue_jobs` — Create, run, and manage ETL jobs
- `manage_aws_glue_crawlers` — Configure automated data discovery
- `manage_aws_glue_classifiers` — Manage data format classifiers
- `manage_aws_glue_crawler_management` — Manage crawler schedules and metrics

### Glue Interactive Sessions Tools
- `manage_aws_glue_sessions` — Manage Spark/Ray interactive sessions
- `manage_aws_glue_statements` — Execute code in sessions

### Glue Workflow Tools
- `manage_aws_glue_workflows` — Orchestrate ETL activities
- `manage_aws_glue_triggers` — Automate job execution

### Glue Commons Tools
- `manage_aws_glue_usage_profiles` — Resource allocation profiles
- `manage_aws_glue_security_configurations` — Encryption configurations
- `manage_aws_glue_encryption` — Catalog encryption settings
- `manage_aws_glue_resource_policies` — Resource access policies

### EMR EC2 Tools
- `manage_aws_emr_clusters` — Full cluster lifecycle management
- `manage_aws_emr_ec2_instances` — Instance fleet and group management
- `manage_aws_emr_ec2_steps` — Submit and manage processing steps

### EMR Serverless Tools
- `manage_aws_emr_serverless_applications` — Serverless application lifecycle
- `manage_aws_emr_serverless_job_runs` — Submit and monitor job runs

### Athena Tools
- `manage_aws_athena_query_executions` — Execute and manage SQL queries
- `manage_aws_athena_named_queries` — Saved query management
- `manage_aws_athena_data_catalogs` — Data catalog configuration
- `manage_aws_athena_databases_and_tables` — Schema exploration
- `manage_aws_athena_workgroups` — Workgroup administration

### Common Resource Tools
- `create_data_processing_role` — Create IAM roles for data services
- `get_policies_for_role` — Review role permissions
- `get_roles_for_service` — Find service-specific roles
- `add_inline_policy` — Add custom IAM policies
- `list_s3_buckets` — List data processing buckets
- `upload_to_s3` — Upload scripts to S3
- `analyze_s3_usage_for_data_processing` — Analyze S3 usage patterns

## Best Practices

### General
- Always start in **read-only mode** to explore before making changes
- Use `list` operations before `create` to understand existing resources
- Leverage Glue Data Catalog as the central metadata store across all services
- Tag resources consistently for cost tracking and governance

### Glue ETL
- Use Glue Interactive Sessions for iterative development before creating production jobs
- Set up crawlers with appropriate classifiers for your data formats
- Use workflows and triggers for complex multi-job orchestration
- Monitor job bookmarks to avoid reprocessing data

### EMR
- Use EMR Serverless for intermittent workloads to reduce costs
- Use EMR EC2 clusters for long-running or latency-sensitive workloads
- Configure auto-scaling policies for variable workloads
- Use spot instances in instance fleets for cost optimization

### Athena
- Partition your data to reduce query costs and improve performance
- Use workgroups to control costs with query result limits
- Save frequently-used queries as named queries for reuse
- Use columnar formats (Parquet, ORC) for better query performance

## Security Considerations

⚠️ **Privacy Notice**: This MCP server executes AWS API calls using your credentials and shares response data with your AI model provider. Users are responsible for understanding their AI provider's data handling practices.

⚠️ **Write Mode**: When `--allow-write` is enabled, the server can create, modify, and delete AWS resources. Only enable in trusted environments.

⚠️ **Sensitive Data**: When `--allow-sensitive-data-access` is enabled, query results, connection passwords, and job outputs become accessible. Use with caution.

⚠️ **Resource Safety**: The server can only modify/delete resources it originally created (tagged with MCP-managed tags), unless `CUSTOM_TAGS=true` is set.
