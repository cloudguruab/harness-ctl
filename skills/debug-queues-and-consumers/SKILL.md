---
name: debug-queues-and-consumers
description: "Investigate message routing, delivery, acknowledgments, consumer health, and backlogs in asynchronous systems. Use for delayed, missing, duplicate, or repeatedly failing messages."
---

# Debug Queues and Consumers


## Inputs
- Broker and version, queue or topic, producers and consumers, symptoms, time window, delivery guarantees, and permitted access. Provide relevant configuration and sanitized logs when available.

## Workflow
1. Map the message path from producer to broker, routing or subscription, queue or partition, and consumer. Identify expected acknowledgment, retry, ordering, and retention behavior for the actual system.
2. Inspect publish and delivery rates, queue depth or lag, consumer health, error rates, and resource pressure. Align timestamps and look for recent configuration or deployment changes.
3. Verify routing or subscription configuration, permissions, message format, consumer capacity, and acknowledgment behavior. For RabbitMQ, inspect exchanges, bindings, routing keys, and queue type as applicable; do not generalize their semantics to other brokers.
4. Trace a sanitized message ID through logs. Check retries, duplicates, dead-letter destinations, poison messages, and idempotency. A backlog alone does not prove data loss.
5. Rank hypotheses and run a safe, low-volume test with permission. Propose containment and a durable fix; include operational tradeoffs and a rollback.
6. Verify recovery using queue or lag trends and successful end-to-end processing, not queue depth alone.

## Output
- Message path and observed behavior
- Evidence and likely causes
- Safe next checks, proposed remediation, validation, and unresolved risks

## Guardrails
Never purge queues, replay messages, change acknowledgments, or scale production consumers without approval. Redact payloads and avoid exposing sensitive messages.

## Related skills

- `troubleshoot-kubernetes-deployments`
- `investigate-performance-bottlenecks`
