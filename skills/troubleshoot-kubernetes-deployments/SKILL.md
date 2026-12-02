---
name: troubleshoot-kubernetes-deployments
description: "Diagnose Kubernetes or OpenShift deployment and workload failures using status, events, logs, configuration, and rollout history. Use for unhealthy pods, failed rollouts, or service connectivity problems."
---

# Troubleshoot Kubernetes Deployments


## Inputs
- Cluster context, namespace, workload name, symptoms, time window, recent change, and access level. Clarify whether the cluster is production.

## Workflow
1. Confirm the active context and namespace using read-only checks. Inspect workload, pod, node, and rollout status; capture recent events and relevant timestamps.
2. Classify the failure: scheduling, image pull, startup, readiness or liveness, resource limits, configuration, authorization, storage, or networking. Read logs, including previous container logs when relevant.
3. Trace relevant manifests and deployment mechanism back to the repository. Compare desired and observed state, recent changes, and dependencies without dumping secret values.
4. Test the most likely hypothesis with the least intrusive check. For connectivity, follow service selectors, endpoints, DNS, network policies, and application ports as applicable.
5. Propose a narrowly scoped fix with expected effect and rollback. If authorized, apply it in an appropriate environment and verify rollout, health, and representative behavior.
6. Summarize what was observed versus inferred, including any inaccessible cluster evidence.

## Output
- Context, namespace, workload, and impact
- Evidence and prioritized causes
- Proposed or applied fix, validation, rollback, and gaps

## Guardrails
Do not restart workloads, alter resource limits, delete pods or volumes, or change production configuration without approval. Avoid exposing secrets from manifests or logs.

## Related skills

- `debug-queues-and-consumers`
- `investigate-performance-bottlenecks`
