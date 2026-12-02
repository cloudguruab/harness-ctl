# Repo layout

harness-ctl is the control repo. The model is not in this repo. An application checkout is not in this repo.

## Folders

```text
src/harness/          Python core
skills/               public skills
packs/                committed skill bundles
docs/                 human documentation
.opencode/agents/     the primary agent
.opencode/commands/   /duck and /scaffold
.opencode/skills/     generated public skills and the private folder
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
| `catalog/` | skill discovery and the pack registry |
| `guard/` | file size, pull-request size, and mode |
| `install/` | copy skills into `.opencode/skills/` |
| `providers/` | client adapters |

## Rules

- The core does not import code from a pack.
- A skill is a folder with `SKILL.md`.
- Private skills live in `.opencode/skills/private/` and never enter git.
- Each file stays under 500 lines.
- Each pull request stays under 500 changed lines.
