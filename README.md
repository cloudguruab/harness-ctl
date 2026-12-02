# harness-ctl

Clone this repo. Run one command. OpenCode then has the `lesson` agent.

This repo controls the agent. It does not hold the projects you build.

## Start

```bash
git clone https://github.com/cloudguruab/harness-ctl.git
cd harness-ctl
make setup
opencode
```

`make setup` links `harness-ctl` into `~/.local/bin`. Open a new terminal if that directory was not already on your `PATH`.

## Modes

Use a command to set the mode. The same modes work inside the `lesson` agent.

| Command | Mode | What you get |
|---|---|---|
| `/duck` | Read | The agent reads, traces, and explains. It does not edit files. |
| `/scaffold` | Build | The agent plans, edits, and runs checks. |

In `/duck`, the agent asks one question at a time. It shows the skill it used.

In `/scaffold`, the agent makes the smallest correct change. It stops at the first failed check and keeps the change under 500 lines.

## Session

The agent runs these stages in order.

1. Context. Read the repo before a plan.
2. Plan. Name the files, the risk, and the check.
3. Build. Load one skill. Make one change.
4. Validate. Run the project checks.
5. Review. Check the diff.
6. Record. State what changed, what passed, and what is still open.

A build turn ends with `Changed`, `Checked`, `Open`, and `Next`.

## Everyday commands

```bash
make check                              # lint, test, and validate skills
harness-ctl lint README.md              # check prose
harness-ctl eval --input scores.json    # score and rank output
harness-ctl packs add /path/to/skill-bundle
harness-ctl skills list                 # list public and private skills
```

`harness` is an alias for `harness-ctl`.

## Packs

A pack is a skill bundle in a git checkout. `packs add` writes `plugin.json` when that file is missing, then copies the bundle skills into `.opencode/skills/`.

```bash
harness-ctl packs add /path/to/skill-bundle
harness-ctl install
```

## Skills

Public skills live in `skills/`. Git tracks them. The list is in `skills/README.md`.

Private skills live in `.opencode/skills/private/`. Git ignores that folder, and OpenCode still reads it.

```bash
make private
harness-ctl skills new my-skill --private
```

Use a private skill for a local convention. Do not copy it into `skills/`.

## Docs

- `docs/architecture.md` is the public design.
- `docs/packs.md` explains skill bundles.
- `docs/lint.md` explains the prose checks.
- `docs/contributing.md` explains a change to this repo.

## License

Apache-2.0. See `LICENSE`.
