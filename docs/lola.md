# Lola

Lola installs skill bundles. The package name is `lola-ai`. The command is `lola`.

This repo does not import Lola. Lola needs Python 3.13. This repo stays on Python 3.11.

## What setup runs

The module is `plugin.json`, the `skills/` folder, and the command files. `make setup` and `make install` run `scripts/install-skills.sh`.

The script registers this checkout, then installs its skills and commands for OpenCode.

```bash
lola mod add . --name harness-ctl
lola install harness-ctl -a opencode -f . --post-install scripts/install-agent.sh
```

Install Lola before setup.

```bash
uv tool install lola-ai
```

## Commands and the agent

The duck command and the scaffold command live in `dev.getlola/commands/`. Lola copies those files into `.opencode/commands/`.

`harness-ctl` stays a primary agent. Lola marks a generated agent as a subagent. `scripts/install-agent.sh` copies `dev.getlola/agents/harness-ctl.md` after install.

```bash
lola install harness-ctl -a opencode -f . --post-install scripts/install-agent.sh
```

## After a skill edit

Run `make install` in this checkout. The script refreshes the Lola copy and installs the skills again.
