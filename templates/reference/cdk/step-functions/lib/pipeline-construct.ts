import * as cdk from 'aws-cdk-lib';
import * as sfn from 'aws-cdk-lib/aws-stepfunctions';
import * as tasks from 'aws-cdk-lib/aws-stepfunctions-tasks';
import * as glue from 'aws-cdk-lib/aws-glue';
import * as iam from 'aws-cdk-lib/aws-iam';
import * as sns from 'aws-cdk-lib/aws-sns';
import { Construct } from 'constructs';

/**
 * Configuration for a single job in the pipeline.
 */
export interface PipelineJobConfig {
  /** Job name (must match Glue job name) */
  readonly jobName: string;
  /** Jobs this job depends on (empty = no dependencies) */
  readonly dependsOn: string[];
  /** Job type */
  readonly type: 'pyspark' | 'python-shell';
}

/**
 * Configuration for the pipeline orchestration construct.
 */
export interface PipelineConstructProps {
  /** Pipeline name */
  readonly pipelineName: string;
  /** Orchestration pattern */
  readonly pattern: 'sequential' | 'parallel' | 'dag';
  /** Jobs in the pipeline */
  readonly jobs: PipelineJobConfig[];
  /** Retry configuration */
  readonly retryAttempts?: number;
  /** Backoff rate for retries */
  readonly backoffRate?: number;
  /** SNS topic for failure notifications */
  readonly notificationTopic: sns.ITopic;
  /** Environment name */
  readonly environment: string;
}

/**
 * L3 Construct for Step Functions pipeline orchestration.
 *
 * Generates a state machine based on the configured pattern:
 * - sequential: Jobs run one after another
 * - parallel: Independent jobs run simultaneously, join at dependents
 * - dag: Full dependency graph with maximum parallelism
 */
export class PipelineConstruct extends Construct {
  public readonly stateMachine: sfn.StateMachine;

  constructor(scope: Construct, id: string, props: PipelineConstructProps) {
    super(scope, id);

    const retryConfig: sfn.RetryProps = {
      maxAttempts: props.retryAttempts ?? 2,
      backoffRate: props.backoffRate ?? 2.0,
      interval: cdk.Duration.seconds(10),
      errors: ['States.TaskFailed'],
    };

    // Build state machine definition based on pattern
    const definition = this.buildDefinition(props, retryConfig);

    // Create failure notification state
    const notifyFailure = new tasks.SnsPublish(this, 'NotifyFailure', {
      topic: props.notificationTopic,
      message: sfn.TaskInput.fromJsonPathAt('$.error'),
      subject: `Pipeline Failed: ${props.pipelineName} (${props.environment})`,
    });

    // Create execution role (least privilege)
    const role = new iam.Role(this, 'ExecutionRole', {
      assumedBy: new iam.ServicePrincipal('states.amazonaws.com'),
      description: `Step Functions execution role for ${props.pipelineName}`,
    });

    // Grant permission to start Glue jobs
    role.addToPolicy(new iam.PolicyStatement({
      actions: ['glue:StartJobRun', 'glue:GetJobRun', 'glue:GetJobRuns', 'glue:BatchStopJobRun'],
      resources: props.jobs.map(job =>
        `arn:aws:glue:${cdk.Aws.REGION}:${cdk.Aws.ACCOUNT_ID}:job/${job.jobName}`
      ),
    }));

    // Grant SNS publish for notifications
    props.notificationTopic.grantPublish(role);

    this.stateMachine = new sfn.StateMachine(this, 'StateMachine', {
      stateMachineName: `${props.pipelineName}-${props.environment}`,
      definitionBody: sfn.DefinitionBody.fromChainable(definition),
      role,
      timeout: cdk.Duration.hours(4),
      tracingEnabled: true,
      logs: {
        destination: new cdk.aws_logs.LogGroup(this, 'LogGroup', {
          logGroupName: `/aws/stepfunctions/${props.pipelineName}-${props.environment}`,
          retention: cdk.aws_logs.RetentionDays.THREE_MONTHS,
        }),
        level: sfn.LogLevel.ALL,
      },
    });
  }

  private buildDefinition(
    props: PipelineConstructProps,
    retryConfig: sfn.RetryProps,
  ): sfn.IChainable {
    const jobStates = new Map<string, tasks.GlueStartJobRun>();

    // Create Glue job run states
    for (const job of props.jobs) {
      const state = new tasks.GlueStartJobRun(this, `Run-${job.jobName}`, {
        glueJobName: job.jobName,
        integrationPattern: sfn.IntegrationPattern.RUN_JOB,
        arguments: sfn.TaskInput.fromObject({
          '--environment': props.environment,
          '--correlation_id.$': '$$.Execution.Id',
        }),
      });
      state.addRetry(retryConfig);
      jobStates.set(job.jobName, state);
    }

    // Build chain based on pattern
    switch (props.pattern) {
      case 'sequential':
        return this.buildSequential(props.jobs, jobStates);
      case 'parallel':
      case 'dag':
        return this.buildDAG(props.jobs, jobStates);
      default:
        return this.buildSequential(props.jobs, jobStates);
    }
  }

  private buildSequential(
    jobs: PipelineJobConfig[],
    states: Map<string, tasks.GlueStartJobRun>,
  ): sfn.IChainable {
    let chain: sfn.IChainable = states.get(jobs[0].jobName)!;
    for (let i = 1; i < jobs.length; i++) {
      chain = (chain as sfn.Chain).next(states.get(jobs[i].jobName)!);
    }
    return chain;
  }

  private buildDAG(
    jobs: PipelineJobConfig[],
    states: Map<string, tasks.GlueStartJobRun>,
  ): sfn.IChainable {
    // Group jobs into waves (topological sort)
    const waves = this.topologicalSort(jobs);

    let chain: sfn.IChainable | undefined;

    for (const wave of waves) {
      if (wave.length === 1) {
        const state = states.get(wave[0].jobName)!;
        chain = chain ? (chain as sfn.Chain).next(state) : state;
      } else {
        // Parallel execution for independent jobs in same wave
        const parallel = new sfn.Parallel(this, `Wave-${wave.map(j => j.jobName).join('-')}`);
        for (const job of wave) {
          parallel.branch(states.get(job.jobName)!);
        }
        chain = chain ? (chain as sfn.Chain).next(parallel) : parallel;
      }
    }

    return chain!;
  }

  private topologicalSort(jobs: PipelineJobConfig[]): PipelineJobConfig[][] {
    const waves: PipelineJobConfig[][] = [];
    const completed = new Set<string>();

    while (completed.size < jobs.length) {
      const wave = jobs.filter(
        job => !completed.has(job.jobName) &&
               job.dependsOn.every(dep => completed.has(dep))
      );
      if (wave.length === 0) break; // Prevent infinite loop on circular deps
      waves.push(wave);
      wave.forEach(job => completed.add(job.jobName));
    }

    return waves;
  }
}
