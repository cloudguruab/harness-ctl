# Working on the harness

This repo is the harness. The model is not.

## Rules

- Keep each change under 500 changed lines.
- Run `make check` before you push.
- Do not commit `.env`, secrets, or anything under `.opencode/skills/private/`.
- Do not import pack code from `src/harness/`.
- Put prose rules in `src/harness/lint/data/`, not in Python.
- Put reusable guidance in `skills/`, not in the agent prompt.
- Keep the agent prompt short. It routes to skills; it does not repeat them.

## Layout

- `src/harness/` — CLI, lint, eval, guard, install, catalog
- `skills/` — public skills, one `SKILL.md` per folder
- `.opencode/skills/private/` — private skills, gitignored
- A pack is a skill bundle. The core does not import pack code.
- Do not commit an application into this repo.
- `.opencode/agents/` — the primary agent
- `.opencode/commands/` — `/duck` and `/scaffold`
- `docs/` — human documentation

## Checks

```bash
make lint
make test
make check
```

`make check` is the gate. It runs the linter, pytest, skill validation, and the
500-line file budget.
