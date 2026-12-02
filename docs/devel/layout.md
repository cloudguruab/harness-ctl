# Repo layout

harness-ctl is a skills template for sandboxed coding agents. It holds the agent, skills, and checks. The model stays outside this repo. Keep application code in the checkout that owns it.

## Folders

```text
src/harness/          Python core
skills/               public skills
docs/                 human documentation
plugin.json           module manifest for Lola
scripts/              setup and local CI helpers
commands/             /duck and /scaffold source
dev.getlola/agents/   primary agent source
.opencode/agents/     installed primary agent
.opencode/commands/   installed /duck and /scaffold
.opencode/skills/     skills copied by Lola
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
| `catalog/` | skill discovery |
| `guard/` | file size, pull-request size, and mode |
| `providers/` | client adapters |

## Rules

- The core does not import code from a skill bundle.
- A skill is a folder with `SKILL.md`.
- Each file stays under 1500 lines.
- Each pull request stays under 500 changed lines.
