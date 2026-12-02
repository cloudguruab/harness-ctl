# Lola

Lola installs skill bundles. The package name is `lola-ai`. The command is `lola`.

This repo does not import Lola. Lola needs Python 3.13. This repo stays on Python 3.11.

## What setup runs

The module is `plugin.json` plus the `skills/` folder. `make setup` and `make install` run `scripts/install-skills.sh`.

The script registers this checkout, then installs its skills for OpenCode.

```bash
lola mod add . --name harness-ctl
lola install harness-ctl -a opencode -f .
```

Install Lola before setup.

```bash
uv tool install lola-ai
```

## What stays in git

`.opencode/agents/lesson.md` is the primary agent. Commit that file. Do not let Lola generate it.

The OpenCode target in Lola sets every generated agent to `mode: subagent`. `lesson` is a primary agent. A generated copy loses that mode.

The duck command and the scaffold command stay in `.opencode/commands/`. A clone can run them before Lola runs.

## After a skill edit

Run `make install` in this checkout. The script refreshes the Lola copy and installs the skills again.
