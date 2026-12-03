# Working on the harness

This repo is the harness. The model is not.

## Rules

- Keep each change under 500 changed lines.
- Run `make check` before you push.
- Do not commit `.env` or secrets.
- Do not import bundle code from `src/harness/`.
- Put prose rules in `src/harness/lint/data/`, not in Python.
- Put reusable guidance in `skills/`, not in the agent prompt.
- Keep the agent prompt short. It routes to skills; it does not repeat them.

## Layout

- `src/harness/` — CLI, lint, eval, guard, catalog
- `skills/` — skills, one `SKILL.md` per folder
- A skill bundle is a separate git checkout. Lola installs it.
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
1500-line file budget.

<!-- lola:instructions:start -->
<!-- lola:module:harness-ctl:start -->
# Working on the harness

This repo is the harness. The model is not.

## Rules

- Keep each change under 500 changed lines.
- Run `make check` before you push.
- Do not commit `.env` or secrets.
- Do not import bundle code from `src/harness/`.
- Put prose rules in `src/harness/lint/data/`, not in Python.
- Put reusable guidance in `skills/`, not in the agent prompt.
- Keep the agent prompt short. It routes to skills; it does not repeat them.

## Layout

- `src/harness/` — CLI, lint, eval, guard, catalog
- `skills/` — skills, one `SKILL.md` per folder
- A skill bundle is a separate git checkout. Lola installs it.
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
1500-line file budget.

<!-- lola:instructions:start -->
<!-- lola:module:harness-ctl:start -->
# Working on the harness

This repo is the harness. The model is not.

## Rules

- Keep each change under 500 changed lines.
- Run `make check` before you push.
- Do not commit `.env` or secrets.
- Do not import bundle code from `src/harness/`.
- Put prose rules in `src/harness/lint/data/`, not in Python.
- Put reusable guidance in `skills/`, not in the agent prompt.
- Keep the agent prompt short. It routes to skills; it does not repeat them.

## Layout

- `src/harness/` — CLI, lint, eval, guard, catalog
- `skills/` — skills, one `SKILL.md` per folder
- A skill bundle is a separate git checkout. Lola installs it.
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
1500-line file budget.

<!-- lola:instructions:start -->
<!-- lola:module:harness-ctl:start -->
# Working on the harness

This repo is the harness. The model is not.

## Rules

- Keep each change under 500 changed lines.
- Run `make check` before you push.
- Do not commit `.env` or secrets.
- Do not import bundle code from `src/harness/`.
- Put prose rules in `src/harness/lint/data/`, not in Python.
- Put reusable guidance in `skills/`, not in the agent prompt.
- Keep the agent prompt short. It routes to skills; it does not repeat them.

## Layout

- `src/harness/` — CLI, lint, eval, guard, catalog
- `skills/` — skills, one `SKILL.md` per folder
- A skill bundle is a separate git checkout. Lola installs it.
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
1500-line file budget.
<!-- lola:module:harness-ctl:end -->
<!-- lola:instructions:end -->
<!-- lola:module:harness-ctl:end -->
<!-- lola:instructions:end -->
<!-- lola:module:harness-ctl:end -->
<!-- lola:instructions:end -->
<!-- lola:module:harness-ctl:end -->
<!-- lola:instructions:end -->
