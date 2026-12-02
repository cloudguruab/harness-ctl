# Repo layout

The harness is the wrapper around the model. The model is not part of this repo.

## Folders

```text
harness/
  src/harness/          Python core
  skills/               public skills, one SKILL.md per folder
  packs/                optional capabilities, each with plugin.json
  .opencode/agents/     the primary agent
  .opencode/commands/   /duck and /scaffold
  .opencode/skills/     generated public skills and the private folder
  docs/                 human documentation
  tests/                pytest
```

## Python core

| Module | Role |
|---|---|
| `cli.py` | command line entry point |
| `const.py` | environment names and defaults |
| `config.py` | typed settings and class loading |
| `lint/` | prose linter and rule data |
| `eval/` | rubric scoring and ranking |
| `catalog/` | skill and pack discovery |
| `guard/` | file size, PR size, and mode |
| `install/` | copy skills into `.opencode/skills/` |
| `providers/` | client adapters |

## Rules

- The core does not import pack code.
- A pack has `plugin.json` and a `README.md`.
- A skill is a folder with `SKILL.md`.
- Private skills live in `.opencode/skills/private/` and never enter git.
- Each file stays under 500 lines.
- Each pull request stays under 500 changed lines.

## Packs

| Pack | What it adds |
|---|---|
| `django-starter` | a Django backend template at `packs/django-starter/`, copied by `make new-django` |
| `containerized-devstack` | a pinned clone, not vendored |
| `os-migrate` | a reference pack, not vendored |

## The five gaps

| Gap | What closes it |
|---|---|
| No execution | `harness` CLI, `make` targets, tools |
| No durable state | repo files, skills, packs, private folder |
| No fresh knowledge | `skills/`, `docs/`, linter rules, pack catalog |
| No self-verification | `harness lint`, `harness eval`, `guard`, pytest, CI |
| No environment | `make setup`, venv, pre-commit, `act`, devstack pack |
