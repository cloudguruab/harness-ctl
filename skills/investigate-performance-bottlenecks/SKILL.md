---
name: investigate-performance-bottlenecks
description: "Diagnose latency, throughput, or resource bottlenecks across application, network, and data layers. Use when performance regresses or a system cannot meet an agreed objective."
---

# Investigate Performance Bottlenecks


## Inputs
- Workload, affected operation, baseline and current measurements, target or SLO, time window, environment, and constraints on profiling or load testing.

## Workflow
1. Define the metric and scope: throughput, error rate, latency distribution such as p95/p99, or resource saturation. Gather comparable baseline data and workload characteristics.
2. Trace the critical path across client, application, dependencies, network, and storage. Identify where time is spent using available traces, metrics, and logs.
3. Inspect relevant resource utilization, query plans or slow queries, connection pools, cache hit rates, queue lag, and network behavior as applicable. Correlation is not proof of causation.
4. Rank hypotheses by evidence and likely impact. Run the smallest controlled experiment possible, changing one variable and keeping workload and environment comparable.
5. Recommend a targeted change with tradeoffs, expected effect, rollout, and rollback. If authorized, implement and measure again under comparable conditions.
6. Report observed before-and-after results, sample size and limitations. When measurements are unavailable, provide a measurement plan rather than invented numbers.

## Output
- Objective, workload, and baseline
- Critical-path evidence and bottleneck hypothesis
- Experiment or fix, measured result, tradeoffs, and remaining unknowns

## Guardrails
Obtain approval before production profiling, load tests, configuration changes, or costly experiments. Avoid exposing sensitive trace or query data.

## Related skills

- `debug-queues-and-consumers`
- `debug-ci-pipelines`
