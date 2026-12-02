# Lola

Lola is the skills package manager. The package name is `lola-ai`. The command is `lola`.

harness-ctl does not import Lola. The two tools do different jobs.

| Tool | Job |
|---|---|
| `harness-ctl install` | Copy `skills/` into this checkout at `.opencode/skills/` |
| `lola install` | Install this module into another assistant or another project |

## Why this repo is a Lola module

The root `plugin.json` and the `skills/` folder match the Agent Plugins layout. Lola can register this checkout and install its skills.

```bash
lola mod add /path/to/harness-ctl
lola install harness-ctl -a opencode
```

Run those commands from the project that needs the skills. You need a local Lola checkout or install. Lola requires Python 3.13 or newer. harness-ctl supports Python 3.11, so Lola stays a tool, not a library dependency.

## What Lola does not install

The primary agent is `.opencode/agents/lesson.md`. Commit it. Do not generate it with Lola.

The OpenCode target in Lola sets every generated agent to `mode: subagent`. `lesson` is a primary agent. A generated copy loses that mode.

`/duck` and `/scaffold` are committed commands for the same reason. Lola can install commands, but these two stay in the repo so a clone works before you run Lola.

## When to use which command

- Use `make setup` on a fresh clone of this repo.
- Use `harness-ctl install` when you change a public skill and want this checkout to see it.
- Use `lola install` when another project needs the same public skills.
