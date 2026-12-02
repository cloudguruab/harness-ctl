# Contributing

Change the control repo. Do not add a project tree to it.

## Before you push

```bash
make check
```

`make check` runs the linter, pytest, skill validation, and the 500-line file budget.

Keep each pull request under 500 changed lines. Run `harness-ctl guard size` before you push.

## Rules

- Do not commit `.env`, secrets, or `.opencode/skills/private/`.
- Do not commit an application into this repo.
- A pack is a skill bundle. Commit one under `packs/<name>/`, or register an external git checkout.
- Do not import pack code from `src/harness/`.
- Put prose rules in `src/harness/lint/data/`, not in Python.
- Put reusable guidance in `skills/`, not in the agent prompt.
- Keep the agent prompt short. It routes to skills.

## Layout

```text
src/harness/     command, linter, eval, guard, install, catalog
skills/          public skills
docs/            human documentation
.opencode/       agent, commands, and the ignored private skill folder
```

## A skill change

1. Edit `skills/<name>/SKILL.md`, or run `harness-ctl skills new <name>`.
2. Keep the folder name equal to the `name` field.
3. Keep the file under 500 lines.
4. Run `harness-ctl skills validate`.

A private skill uses `--private`. It does not enter git.

## A linter change

Add the rule to `src/harness/lint/data/ste.yaml` or `slop.yaml`. Do not hard-code the phrase list in Python. Add a test in `tests/test_lint.py`.

## CI

GitHub Actions runs lint, tests, skill validation, and the pull-request size check. Run the same workflow locally with `make act`. Read `docs/devel/ci-with-act.md`.
