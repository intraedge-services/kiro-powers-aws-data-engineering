---
inclusion: fileMatch
fileMatchPattern: "**/cdk/**,**/infra/**,**/*-stack.ts,**/*.construct.ts"
---

# CDK Patterns — AWS Data Engineering

These rules activate when working on CDK infrastructure files.

## Construct Hierarchy

### Rule: Use L2 + custom L3 constructs
- Use L2 constructs for standard resources (s3.Bucket, iam.Role)
- Create custom L3 constructs for complex patterns (DataLakeConstruct, GlueJobConstruct)
- Avoid L1 (Cfn*) unless L2 doesn't support a feature
- Document why if L1 is used

### Rule: Construct composition
```typescript
// Main stack composes L3 constructs
export class DataEngineeringStack extends Stack {
  constructor(scope: Construct, id: string, props: DataEngStackProps) {
    super(scope, id, props);
    
    const dataLake = new DataLakeConstruct(this, 'DataLake', { ... });
    const glueJob = new GlueJobConstruct(this, 'GlueJob', { ... });
    const observability = new ObservabilityConstruct(this, 'Observability', { ... });
    
    // Apply tagging to ALL resources
    Aspects.of(this).add(new EnterpriseTaggingAspect(props.tagging));
  }
}
```

---

## Security (MANDATORY)

### Rule: Encryption at rest (SECURITY-01)
```typescript
// S3 — always encrypted
const bucket = new s3.Bucket(this, 'DataBucket', {
  encryption: s3.BucketEncryption.S3_MANAGED, // or KMS_MANAGED
  enforceSSL: true,  // Reject non-HTTPS requests
  blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
});

// Glue — security configuration
const securityConfig = new glue.CfnSecurityConfiguration(this, 'SecurityConfig', {
  name: `${props.projectName}-${props.environment}-security`,
  encryptionConfiguration: {
    s3Encryptions: [{ s3EncryptionMode: 'SSE-S3' }],
    cloudWatchEncryption: { cloudWatchEncryptionMode: 'SSE-KMS', kmsKeyArn: key.keyArn },
    jobBookmarksEncryption: { jobBookmarksEncryptionMode: 'CSE-KMS', kmsKeyArn: key.keyArn },
  },
});
```

### Rule: IAM least privilege (SECURITY-06)
```typescript
// CORRECT — specific actions and resources
role.addToPolicy(new iam.PolicyStatement({
  effect: iam.Effect.ALLOW,
  actions: ['s3:GetObject', 's3:ListBucket'],
  resources: [
    bucket.bucketArn,
    bucket.arnForObjects(`${sourcePath}/*`),
  ],
}));

// WRONG — wildcard actions or resources
role.addToPolicy(new iam.PolicyStatement({
  actions: ['s3:*'],           // NEVER
  resources: ['*'],            // NEVER
}));
```

### Rule: Separate read and write permissions
```typescript
// Read permissions
role.addToPolicy(new iam.PolicyStatement({
  actions: ['s3:GetObject', 's3:ListBucket'],
  resources: [sourceBucket.bucketArn, sourceBucket.arnForObjects('*')],
}));

// Write permissions (separate statement)
role.addToPolicy(new iam.PolicyStatement({
  actions: ['s3:PutObject', 's3:DeleteObject'],
  resources: [targetBucket.arnForObjects(`${targetPath}/*`)],
}));
```

### Rule: Block public access on all S3 buckets
```typescript
// ALWAYS include this
blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
```

---

## Multi-Environment

### Rule: Environment-specific configuration via CDK context
```typescript
// bin/app.ts
const app = new cdk.App();
const env = app.node.tryGetContext('environment') || 'dev';
const config = loadConfig(env);  // Load from data-eng-config.yaml

new DataEngineeringStack(app, `${config.project.name}-${env}-stack`, {
  env: { account: config.environments[env].account, region: config.environments[env].region },
  environment: env,
  config: config,
});
```

### Rule: Environment-specific resource sizing
```typescript
// Worker count varies by environment
const workerCount = props.config.environments[props.environment].settings.numberOfWorkers;
const workerType = props.config.environments[props.environment].settings.workerType;
```

---

## Tagging

### Rule: Use CDK Aspect for tagging
```typescript
export class EnterpriseTaggingAspect implements IAspect {
  constructor(private readonly config: TaggingConfig) {}
  
  visit(node: IConstruct): void {
    if (Tags.of(node)) {
      for (const tag of this.config.required) {
        const value = this.resolveTagValue(tag);
        Tags.of(node).add(tag.key, value);
      }
    }
  }
}

// Apply to entire stack
Aspects.of(stack).add(new EnterpriseTaggingAspect(config.tagging));
```

---

## CloudWatch and Observability

### Rule: Log groups with retention
```typescript
const logGroup = new logs.LogGroup(this, 'JobLogGroup', {
  logGroupName: `/aws/glue/${jobName}`,
  retention: logs.RetentionDays.THREE_MONTHS,  // Minimum 90 days (SECURITY-14)
  removalPolicy: cdk.RemovalPolicy.RETAIN,
});
```

### Rule: Alarms for job failures
```typescript
const failureAlarm = new cloudwatch.Alarm(this, 'JobFailureAlarm', {
  metric: new cloudwatch.Metric({
    namespace: 'Glue',
    metricName: 'glue.driver.aggregate.numFailedTasks',
    dimensionsMap: { JobName: jobName, Type: 'count' },
  }),
  threshold: 1,
  evaluationPeriods: 1,
  alarmActions: [snsTopic],
});
```

---

## Stack Naming

### Rule: Consistent stack and resource naming
```typescript
// Stack: {project}-{env}-{component}
const stackName = `${config.project.name}-${environment}-glue`;

// Resources: {project}-{env}-{resource-type}-{name}
const bucketName = `${config.project.name}-${environment}-bronze`;
const roleName = `${config.project.name}-${environment}-glue-role`;
```

---

## Anti-Patterns (NEVER DO)

- NEVER use `RemovalPolicy.DESTROY` on production data buckets
- NEVER use wildcard IAM actions (`s3:*`, `glue:*`)
- NEVER use wildcard IAM resources (`*`) without documented exception
- NEVER hardcode account IDs or regions — use CDK context/environment
- NEVER skip encryption configuration on any storage resource
- NEVER create S3 buckets without `blockPublicAccess: BLOCK_ALL`
- NEVER use `latest` tags in Docker images or tool versions
- NEVER put secrets in CDK context or environment variables
