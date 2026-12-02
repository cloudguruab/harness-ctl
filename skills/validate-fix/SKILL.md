---
name: validate-fix
description: "Design and run focused verification for a code or configuration change, then report what is and is not proven. Use after implementing a fix or before handing off a patch."
---

# Validate a Fix


## Inputs
- The change or diff, expected behavior, original failure, environment, and known test commands. Include access and cost limits.

## Workflow
1. Inspect the diff and derive concrete acceptance criteria. Identify the original failure and the boundaries the change can affect.
2. Choose the smallest useful verification set: reproduce the original failure if feasible, a regression test, relevant unit or integration tests, and lint or type checks where applicable. Include negative and edge cases.
3. Inspect test commands and fixtures before execution. Use an isolated environment and non-sensitive test data. Ask before commands that mutate production, delete data, make external changes, or incur material cost.
4. Run checks in increasing order of cost. Capture exact commands, exit status, and concise output. If a check fails, distinguish a product regression from a pre-existing or environmental failure using evidence.
5. For operational changes, verify observable behavior and define rollback checks; do not execute rollout or rollback without authorization.
6. Summarize results against each acceptance criterion. Identify untested scenarios and any confidence limits.

## Output
- **Acceptance criteria** and verification method
- **Commands and results**: pass, fail, or not run, with reasons
- **Remaining risks** and recommended next check

## Guardrails
Never report unrun checks as passing or treat a mock as proof of production behavior. Do not overwrite user changes or reveal sensitive logs.

## Related skills

- `review-change`
- `triage-issue`
