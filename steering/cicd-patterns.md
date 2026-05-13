---
inclusion: fileMatch
fileMatchPattern: "**/.github/**,**/pipeline/**,**/Makefile,**/*pipeline*.ts,**/buildspec.yml"
---

# CI/CD Patterns — AWS Data Engineering

These rules activate when working on CI/CD pipeline files.

## Pipeline Structure

### Rule: Multi-environment flow
```
Build → Test → Deploy Dev (auto) → Deploy Staging (auto) → Deploy Prod (manual approval)
```

### Rule: GitHub Actions workflow structure
```yaml
# .github/workflows/deploy.yml
name: Deploy Pipeline
on:
  push:
    branches: [main]

jobs:
  build:
    # Lint, test, package
  deploy-dev:
    needs: build
    environment: dev
  deploy-staging:
    needs: deploy-dev
    environment: staging
  deploy-prod:
    needs: deploy-staging
    environment: prod  # Requires manual approval (environment protection)
```

---

## Build Rules

### Rule: Pin all tool versions
```yaml
# CORRECT
- uses: actions/setup-python@v5
  with:
    python-version: '3.10'

# WRONG
- uses: actions/setup-python@v5
  with:
    python-version: 'latest'  # NEVER use latest
```

### Rule: Build steps must include
1. Install dependencies (pinned versions)
2. Lint (ruff check)
3. Type check (mypy)
4. Format check (black --check)
5. Unit tests (pytest -m unit)
6. Package artifacts (zip Glue scripts)
7. CDK synth (validate infrastructure)

---

## Deployment Rules

### Rule: CDK deployment pattern
```bash
# Deploy to specific environment
cdk deploy --context environment=${ENV} --require-approval never
```

### Rule: Glue script deployment
```bash
# Upload packaged scripts to S3
aws s3 cp dist/${JOB_NAME}.zip s3://${PROJECT}-${ENV}-artifacts/glue-scripts/
```

### Rule: Prod requires manual approval
- GitHub Actions: use `environment: prod` with protection rules
- CodePipeline: use ManualApprovalAction
- NEVER auto-deploy to prod without human approval

### Rule: Staging approval is configurable
- Default: auto-deploy after dev succeeds
- Configurable: can require manual approval for staging too

---

## Security Rules for CI/CD

### Rule: No secrets in pipeline files
- Use GitHub Secrets or AWS Secrets Manager
- Reference via `${{ secrets.AWS_ACCESS_KEY_ID }}`
- NEVER hardcode credentials in workflow files

### Rule: Use OIDC for AWS authentication (preferred)
```yaml
permissions:
  id-token: write
  contents: read

- uses: aws-actions/configure-aws-credentials@v4
  with:
    role-to-assume: arn:aws:iam::ACCOUNT:role/github-deploy-role
    aws-region: us-east-1
```

### Rule: Pinned action versions
```yaml
# CORRECT — pin to specific SHA
- uses: actions/checkout@v4

# WRONG — unpinned
- uses: actions/checkout@main
```

---

## Anti-Patterns (NEVER DO)

- NEVER use `latest` tags for Docker images in CI
- NEVER skip tests to speed up deployment
- NEVER deploy to prod without running tests first
- NEVER store secrets in pipeline definition files
- NEVER use wildcard IAM permissions for deployment roles
