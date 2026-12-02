---
name: review-change
description: "Review a code or configuration change for correctness, regressions, security, operational risk, and missing tests. Use for pull requests, local diffs, or agent-generated patches."
---

# Review a Change


## Inputs
- Diff, branch, or commit range; intended behavior; and repository instructions. Optional: issue context and deployment constraints.

## Workflow
1. Inspect the change and surrounding code, tests, configuration, and call sites. Distinguish the intended behavior from incidental refactoring.
2. Follow data and control flow across changed boundaries. Check error handling, empty and invalid inputs, concurrency, retries, idempotency, backward compatibility, and data migrations where relevant.
3. Check authorization, secrets, untrusted input, and logging of sensitive data. For infrastructure changes, inspect blast radius, rollout and rollback behavior, and permission scope.
4. Compare test coverage with the actual risks. Run focused, safe checks if available and authorized; say what was not run. Do not infer passing status from the presence of tests.
5. Report only actionable findings supported by the diff or surrounding code. Include file and line references, impact, triggering conditions, and a concrete remedy. Rank by severity, not by style preference.
6. If no material findings exist, say so and note residual risks or verification gaps. Do not silently apply fixes during a review-only request.

## Output
- **Findings**, ordered by severity: location, issue, consequence, suggested fix.
- **Questions or assumptions** that could change the assessment.
- **Checks run and not run**; residual risk.

## Guardrails
Avoid speculative findings and invented line numbers. Preserve unrelated work. Never print secrets found during review.

## Related skills

- `validate-fix`
- `house-style`
