# Amazon EMR Processing — Steering Guide

## When This Applies

Load this guide when working with:
- EMR cluster creation and management
- EMR instance fleets and groups
- Step submission (Spark, Hadoop, Hive, Presto)
- EMR Serverless applications and job runs
- Cluster security configuration
- Auto-scaling and cost optimization

## EMR EC2 Best Practices

### Cluster Design
- Use **EMR 7.x** for latest Spark, Hive, and Presto versions
- Choose instance types based on workload:
  - **Compute-optimized** (c5/c6i): CPU-intensive transformations
  - **Memory-optimized** (r5/r6i): Large joins, caching, ML workloads
  - **General purpose** (m5/m6i): Mixed workloads
- Use **instance fleets** over instance groups for better spot availability
- Configure at least 2 core nodes for HDFS replication

### Cost Optimization
- Use **spot instances** for task nodes (can be interrupted safely)
- Use **on-demand** for master and core nodes (data durability)
- Enable **managed scaling** for automatic capacity adjustment
- Set `IdleTimeout` to auto-terminate idle clusters
- Use EMR Serverless for intermittent workloads (pay per use)

### Security
- Always create a security configuration with encryption at rest and in transit
- Use VPC with private subnets for production clusters
- Enable Kerberos for multi-tenant environments
- Use IAM roles (not access keys) for service authentication

## EMR Serverless Best Practices

### When to Use Serverless vs EC2
| Factor | EMR Serverless | EMR EC2 |
|--------|---------------|---------|
| Workload pattern | Intermittent, bursty | Long-running, steady |
| Startup time | ~60 seconds | 5-10 minutes |
| Cost model | Per-second billing | Per-instance-hour |
| Customization | Limited | Full control |
| Persistent storage | No HDFS | HDFS available |
| Interactive | No | Yes (notebooks, SSH) |

### Application Configuration
- Set appropriate `maximumCapacity` to control costs
- Use pre-initialized capacity for latency-sensitive workloads
- Configure auto-start and auto-stop for cost efficiency
- Use Spark 3.4+ runtime for latest optimizations

## Common Patterns

### Create and Use an EMR Cluster
```
1. create_data_processing_role (service: emr) — Create EMR service role
2. manage_aws_emr_clusters (create-security-configuration) — Set up encryption
3. manage_aws_emr_clusters (create-cluster) — Launch the cluster
4. manage_aws_emr_clusters (describe-cluster) — Wait for WAITING state
5. manage_aws_emr_ec2_steps (add-steps) — Submit processing steps
6. manage_aws_emr_ec2_steps (describe-step) — Monitor step progress
7. manage_aws_emr_clusters (terminate-clusters) — Clean up when done
```

### Scale a Running Cluster
```
1. manage_aws_emr_ec2_instances (list-instances) — Check current capacity
2. manage_aws_emr_ec2_instances (modify-instance-fleet) — Adjust target capacity
   OR
   manage_aws_emr_ec2_instances (modify-instance-groups) — Resize groups
3. manage_aws_emr_ec2_instances (list-instances) — Verify scaling
```

### EMR Serverless Workflow
```
1. create_data_processing_role (service: emr) — Create execution role
2. manage_aws_emr_serverless_applications (create-application) — Create app
3. manage_aws_emr_serverless_applications (start-application) — Start it
4. upload_to_s3 — Upload your Spark/Hive script
5. manage_aws_emr_serverless_job_runs (start-job-run) — Submit job
6. manage_aws_emr_serverless_job_runs (get-job-run) — Monitor progress
7. manage_aws_emr_serverless_applications (stop-application) — Stop when done
```

### Monitor Cluster Health
```
1. manage_aws_emr_clusters (list-clusters) — See all clusters
2. manage_aws_emr_clusters (describe-cluster) — Get cluster details
3. manage_aws_emr_ec2_instances (list-instances) — Check instance health
4. manage_aws_emr_ec2_steps (list-steps) — Review step history
```

## Step Types Reference

| Step Type | Use Case | Action on Failure |
|-----------|----------|-------------------|
| Spark | PySpark/Scala jobs | CONTINUE or CANCEL_AND_WAIT |
| Hive | SQL-based ETL | CONTINUE |
| Custom JAR | Java/Scala applications | CANCEL_AND_WAIT |
| Streaming | Real-time processing | CANCEL_AND_WAIT |
| Pig | Data flow scripts | CONTINUE |

## Instance Fleet Configuration

```
Master Fleet: 1 instance
  - On-demand: m5.xlarge or m6i.xlarge
  
Core Fleet: 2-10 instances
  - On-demand: r5.2xlarge (for HDFS durability)
  - Spot: r5.2xlarge, r5.4xlarge, r6i.2xlarge (diversify for availability)
  
Task Fleet: 0-20 instances (auto-scaling)
  - Spot only: c5.2xlarge, c5.4xlarge, c6i.2xlarge
  - Set TargetSpotCapacity based on workload
```

## Troubleshooting

- **Cluster stuck in STARTING**: Check VPC/subnet configuration, verify EMR service role permissions
- **Step fails immediately**: Check script S3 path, verify execution role has S3 access
- **Spot instances terminated**: Diversify instance types in fleet, increase on-demand percentage
- **Out of disk space**: Increase EBS volume size, check HDFS replication factor
- **Serverless job timeout**: Increase `executionTimeoutMinutes`, check for data skew
- **Application won't start**: Verify IAM role trust policy, check VPC security groups
