---
name: build-task-context
description: "Map the code, configuration, conventions, and constraints relevant to a development task before making changes. Use when starting work in an unfamiliar repository, preparing an agent handoff, or resuming work with incomplete context."
---

# Build Task Context


## Inputs
- The desired outcome, repository or working directory, and any relevant issue, logs, or prior decisions.
- Optional: target branch, scope boundaries, known entry points, and verification commands.

## Workflow
1. Restate the outcome and identify unknowns that could change the implementation. Inspect repository instructions and existing changes before planning.
2. Identify the relevant entry points, callers, tests, configuration, dependency manifests, and deployment path. Search narrowly, then follow references; do not read the entire repository by default.
3. Trace the path from input to side effect, including external services, data ownership, failure handling, and trust boundaries when relevant.
4. Record project conventions from actual examples: naming, error handling, logging, test setup, and formatting. Note runtime and dependency versions only when found.
5. Identify likely edit locations, available verification commands, and risks. Separate facts from hypotheses and unresolved questions.
6. Produce a compact handoff with file paths and line references where available. Preserve unrelated user changes; do not modify files during context gathering unless asked.

## Output
- **Goal and scope**
- **Relevant files and data flow**
- **Constraints and conventions**
- **Proposed change and verification**
- **Unknowns and risks**

## Guardrails
Never infer a command or configuration is safe merely because it appears in a repository. Redact secrets from notes. Ask only for missing information that blocks a safe next step.

## Related skills

- `triage-issue`
- `review-change`
