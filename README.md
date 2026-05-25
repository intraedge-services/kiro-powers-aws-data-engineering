# AWS Data Engineering & Processing — Kiro Power

A Kiro Power that provides comprehensive data engineering capabilities across **AWS Glue**, **Amazon EMR** (EC2 + Serverless), and **Amazon Athena** through the official [AWS Data Processing MCP Server](https://awslabs.github.io/mcp/servers/aws-dataprocessing-mcp-server/).

## What This Power Does

Enables natural language interaction with your AWS data processing infrastructure:

- **Data Discovery** — Explore Glue Data Catalog databases, tables, schemas, and connections
- **ETL Development** — Create and manage Glue jobs, interactive sessions, crawlers, and workflows
- **Big Data Processing** — Provision EMR clusters, submit Spark/Hadoop steps, manage scaling
- **Serverless Processing** — Run EMR Serverless applications without infrastructure management
- **SQL Analytics** — Execute Athena queries, manage workgroups, save named queries
- **Infrastructure** — Create IAM roles, manage S3 buckets, configure encryption

---

## Prerequisites

Before installing this power, ensure you have the following:

| Requirement | How to Verify | Install Guide |
|-------------|---------------|---------------|
| **Python 3.10+** | `python3 --version` | [python.org](https://www.python.org/downloads/) |
| **uv package manager** | `uvx --version` | [uv installation](https://docs.astral.sh/uv/getting-started/installation/) |
| **AWS CLI v2** | `aws --version` | [AWS CLI install](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) |
| **Valid AWS credentials** | `aws sts get-caller-identity` | See [AWS Credentials Setup](#aws-credentials-setup) below |

> **Note**: `uvx` is included with `uv`. If you have `uv` installed, `uvx` is already available.

---

## Installation

### Option 1: Install from GitHub (Recommended)

1. Open Kiro → Powers panel → **Add power from GitHub**
2. Enter this repository URL: `https://github.com/YOUR_USERNAME/kiro-powers-aws-data-engineering`
3. The power will be installed and the MCP server registered automatically

### Option 2: Install from Local Path

1. Clone this repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/kiro-powers-aws-data-engineering.git
   ```
2. Open Kiro → Powers panel → **Add power from Local Path**
3. Select the cloned directory

---

## AWS Credentials Setup

**No credentials are stored in this power.** It relies entirely on your local AWS environment using the standard [credential resolution chain](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html):

1. Environment variables (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`)
2. Named profile from `AWS_PROFILE` environment variable
3. Default profile in `~/.aws/credentials`
4. IAM instance role (EC2/ECS/Lambda)

### Option A: Long-term IAM User Credentials

Best for personal development accounts.

```bash
aws configure
```

Enter your Access Key ID (starts with `AKIA`), Secret Access Key, default region, and output format.

Verify:
```bash
aws sts get-caller-identity
```

### Option B: AWS SSO / Identity Center (Recommended for Organizations)

Best for enterprise environments with centralized identity.

```bash
# One-time setup
aws configure sso --profile my-data-eng

# Login (repeat when session expires)
aws sso login --profile my-data-eng

# Set as active profile
export AWS_PROFILE=my-data-eng
```

Verify:
```bash
aws sts get-caller-identity
```

### Option C: Temporary Credentials (Assumed Role / Session Token)

If you receive temporary credentials (access key starts with `ASIA`), you **must** include the session token:

```bash
aws configure set aws_access_key_id ASIAXXXXXXXXXXX
aws configure set aws_secret_access_key YOUR_SECRET_KEY
aws configure set aws_session_token YOUR_SESSION_TOKEN
aws configure set region us-east-1
```

Verify:
```bash
aws sts get-caller-identity
```

> **Important**: Temporary credentials expire. When they do, you'll get `InvalidClientTokenId` errors. Simply refresh and re-run the commands above.

### Option D: Environment Variables

Set credentials directly in your shell (useful for CI/CD or containers):

```bash
export AWS_ACCESS_KEY_ID=AKIAXXXXXXXXXXXXXXXX
export AWS_SECRET_ACCESS_KEY=your-secret-key
export AWS_REGION=us-east-1
# Only needed for temporary credentials:
export AWS_SESSION_TOKEN=your-session-token
```

### Making Credentials Available to Kiro

Kiro's MCP server runs as a separate process. It reads credentials from:
- `~/.aws/credentials` and `~/.aws/config` files ✅ (always works)
- Environment variables set **before** Kiro starts ✅

It does **not** inherit environment variables set in a separate terminal after Kiro is already running. If you update credentials:

1. Save them to `~/.aws/credentials` (using `aws configure` or `aws configure set`)
2. Reconnect the MCP server: Kiro sidebar → MCP Servers → click reconnect on `awslabs.aws-dataprocessing-mcp-server`

---

## Required IAM Permissions

### Minimum (Read-Only)

For browsing catalogs, listing jobs, describing clusters, and viewing metadata:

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
        "glue:BatchGet*",
        "glue:DescribeConnectionType",
        "glue:ListConnectionTypes",
        "glue:ListEntities",
        "glue:DescribeEntity",
        "emr:Describe*",
        "emr:List*",
        "emr:GetManagedScalingPolicy",
        "emr-serverless:Get*",
        "emr-serverless:List*",
        "athena:Get*",
        "athena:List*",
        "athena:BatchGet*",
        "cloudwatch:GetMetricData",
        "logs:DescribeLogGroups",
        "logs:DescribeLogStreams",
        "s3:ListAllMyBuckets",
        "s3:GetBucketLocation",
        "iam:ListRoles",
        "iam:GetRole",
        "iam:ListRolePolicies",
        "iam:ListAttachedRolePolicies",
        "iam:GetRolePolicy",
        "sts:GetCallerIdentity"
      ],
      "Resource": "*"
    }
  ]
}
```

### Full Access (Write Operations)

For creating/modifying resources (when `--allow-write` is enabled):

Add these managed policies to your IAM role/user:
- `AWSGlueServiceRole`
- `AmazonEMRFullAccessPolicy_v2`
- `AmazonAthenaFullAccess`
- `AmazonS3FullAccess` (or scoped to your data buckets)
- `IAMFullAccess` (or scoped to role creation)

> **Security Note**: For production, scope permissions to specific resources rather than using `*`. The above is for development convenience.

---

## Security Modes

The MCP server operates in three security tiers:

| Mode | Flag | What It Enables |
|------|------|-----------------|
| **Read-only** (default) | None | Browse catalogs, list jobs/clusters, view metadata |
| **Write-enabled** | `--allow-write` | Create, update, delete resources (jobs, crawlers, clusters, queries) |
| **Sensitive data** | `--allow-sensitive-data-access` | View query results, connection passwords, job run outputs |

The power ships with `--allow-write` enabled. To run in read-only mode, edit `~/.kiro/settings/mcp.json` after installation and remove `"--allow-write"` from the `args` array.

---

## Post-Installation Configuration

After installing the power, Kiro registers the MCP server in `~/.kiro/settings/mcp.json`. You can customize it:

```json
{
  "mcpServers": {
    "awslabs.aws-dataprocessing-mcp-server": {
      "command": "uvx",
      "args": [
        "awslabs.aws-dataprocessing-mcp-server@latest",
        "--allow-write",
        "--allow-sensitive-data-access"
      ],
      "env": {
        "FASTMCP_LOG_LEVEL": "ERROR",
        "AWS_PROFILE": "my-data-eng",
        "AWS_REGION": "us-west-2"
      }
    }
  }
}
```

### Environment Variables

| Variable | Purpose | Default |
|----------|---------|---------|
| `AWS_REGION` | Target AWS region for all operations | Your AWS CLI default region |
| `AWS_PROFILE` | Named AWS profile to use | Default profile |
| `FASTMCP_LOG_LEVEL` | Server log verbosity (`DEBUG`, `INFO`, `WARNING`, `ERROR`) | `ERROR` |
| `CUSTOM_TAGS` | Set to `"true"` to skip MCP-managed resource tags | Not set (tags enforced) |

---

## Troubleshooting

| Problem | Cause | Fix |
|---------|-------|-----|
| `InvalidClientTokenId` | Expired or missing credentials | Refresh credentials in `~/.aws/credentials`, then reconnect MCP server |
| `UnrecognizedClientException` | Session token missing for temporary creds | Add `aws_session_token` to credentials file |
| `AccessDeniedException` | Insufficient IAM permissions | Attach required policies (see [IAM Permissions](#required-iam-permissions)) |
| MCP server not responding | Server process crashed or not started | Reconnect from Kiro sidebar → MCP Servers |
| Tools not appearing | Power not activated | Mention a keyword like "glue" or "data pipeline" in chat |
| Wrong region | Region not set | Add `AWS_REGION` to env in `~/.kiro/settings/mcp.json` |

---

## Project Structure

```
├── POWER.md                          # Power metadata, onboarding, workflows, tool docs
├── mcp.json                          # MCP server configuration (no credentials)
├── steering/                         # Workflow-specific guidance (loaded on demand)
│   ├── glue-data-catalog.md          # Data Catalog, crawlers, connections
│   ├── glue-etl-pipelines.md         # ETL jobs, interactive sessions, workflows
│   ├── emr-processing.md             # EMR EC2 clusters + EMR Serverless
│   └── athena-analytics.md           # SQL queries, workgroups, optimization
├── README.md                         # This file
└── LICENSE                           # MIT License
```

## MCP Server Details

| Property | Value |
|----------|-------|
| Package | `awslabs.aws-dataprocessing-mcp-server` |
| Version | 0.1.28+ (auto-updates via `@latest`) |
| Source | [AWS Labs MCP Repository](https://github.com/awslabs/mcp) |
| Transport | stdio (via `uvx`) |
| Tools | 30+ tools across Glue, EMR, EMR Serverless, and Athena |
| Docs | [Official Documentation](https://awslabs.github.io/mcp/servers/aws-dataprocessing-mcp-server/) |

---

## Keywords

`glue`, `emr`, `athena`, `etl`, `data catalog`, `spark`, `pyspark`, `data pipeline`, `data engineering`, `crawler`, `data lake`, `data processing`, `emr serverless`, `hive`, `parquet`, `iceberg`, `s3`, `data warehouse`, `sql`, `big data`

---

## Contributing

1. Fork this repository
2. Create a feature branch
3. Make your changes
4. Test locally using **Add power from Local Path**
5. Submit a pull request

## License

MIT
