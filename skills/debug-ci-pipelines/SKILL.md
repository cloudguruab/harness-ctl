---
name: debug-ci-pipelines
description: "Trace a CI failure or slow pipeline through job configuration, execution environment, dependencies, and logs. Use for failed builds, flaky tests, runner issues, or unexpectedly long jobs."
---

# Debug CI Pipelines


## Inputs
- Pipeline or job identifier and link, failing step, expected result, logs, recent changes, and access boundaries. For latency, include a baseline and comparable runs if available.

## Workflow
1. Inspect pipeline configuration, the failing job, dependency graph, runner type, and recent changes. Record whether the issue is isolated, intermittent, or widespread.
2. Locate the first meaningful failure, not just the final exit code. Correlate timestamps across job logs and runner or service logs when accessible. Redact tokens and secrets.
3. Classify likely causes: code or test regression, dependency or cache, permissions, resource exhaustion, networking, service availability, or runner lifecycle. Identify evidence for each candidate.
4. Reproduce the smallest failing command locally or in an isolated runner when safe. Record environment differences, versions, inputs, and artifacts; do not assume local parity.
5. For slowness, break down queue time, provisioning, checkout, build, tests, and teardown. Compare like-for-like runs before recommending caching, sharding, or parallelism.
6. Propose the minimal fix and targeted checks. If editing is authorized, implement and validate it. Include rollback or feature-flag options for shared pipeline changes.

## Output
- Failure or latency breakdown and impact
- Evidence, hypotheses, and reproduction status
- Fix or next experiment; checks and remaining gaps

## Guardrails
Do not rerun expensive or production-affecting pipelines without approval. Avoid broad cache deletion or runner cleanup as a first diagnostic step.

## Related skills

- `validate-fix`
- `investigate-performance-bottlenecks`
