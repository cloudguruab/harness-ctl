---
name: triage-issue
description: "Investigate a software issue by gathering evidence, ranking hypotheses, and selecting the smallest useful diagnostic step. Use for bugs, unexpected behavior, test failures, and ambiguous incidents."
---

# Triage an Issue


## Inputs
- Observed behavior, expected behavior, scope, timing, and any error text, reproduction steps, logs, or recent changes.
- Access constraints and whether the target is local, staging, or production.

## Workflow
1. Establish impact and urgency. Capture the exact error, a sanitized reproduction, affected versions and environment, and what changed. If symptoms suggest an active incident, prioritize containment and escalation over speculative fixes.
2. Inspect repository instructions, current changes, and nearby tests before changing code. Trace the request or operation from entry point to the failing boundary.
3. Check the most relevant evidence: application logs, configuration, dependencies, system health, and recent diffs. Record timestamps and correlation IDs when available; avoid exposing credentials or personal data.
4. List two or three falsifiable hypotheses and the evidence for and against each. Prefer the lowest-risk, highest-information check.
5. Reproduce in a safe environment when possible. Change one variable at a time. Stop and seek approval before production mutations, destructive commands, or expensive tests.
6. If evidence supports a fix and the task authorizes implementation, make the smallest change and run relevant tests. Otherwise provide the next diagnostic action and what its result would mean.

## Output
- **Symptom and impact**
- **Evidence and reproduction status**
- **Ranked hypotheses** with confirming or disconfirming checks
- **Next action or fix**, verification, and remaining uncertainty

## Guardrails
Do not assert root cause from correlation alone. Do not claim a test passed unless it ran. Preserve logs and user changes; redact sensitive values.

## Related skills

- `validate-fix`
- `build-task-context`
