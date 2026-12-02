# harness-ctl

Clone this repo. Run one command. OpenCode then has the `lesson` agent.

This repo controls the agent. It does not hold the projects you build.

## Start

```bash
uv tool install lola-ai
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

## Commands

`harness` is an alias for `harness-ctl`.

### harness-ctl

```bash
harness-ctl --version
harness-ctl lint [PATH ...] [--profile ste|slop|all] [--strict] [--format text|json] [--changed]
harness-ctl eval --input FILE
harness-ctl guard files [--root DIR] [--max N]
harness-ctl guard size [--base REF] [--max N]
harness-ctl guard mode [duck|scaffold] [--check]
harness-ctl skills list
harness-ctl skills validate
harness-ctl skills new NAME [--private]
```

`lint` reads Markdown. The default profile is `all`. `--strict` fails on a warning. `--changed` reads files that git shows as new or edited. `--format json` prints the findings as JSON.

`eval` grades a JSON file you write. Read `docs/lint.md` for the file shape.

`guard files` defaults to 1500 lines. `guard size` defaults to 500 changed lines against `origin/main`. `guard mode` with no value prints the current mode. `--check` prints `duck` or `scaffold`.

`skills new` writes a public skill. `--private` writes under `.opencode/skills/private/`.

### Make

```bash
make help
make setup
make install
make lint
make format
make test
make check
make skills
make private
make act
make clean
```

| Command | What it does |
|---|---|
| `make help` | Print this list |
| `make setup` | Create `.venv`, install pre-commit, link the command, install skills with Lola |
| `make install` | Refresh this checkout in Lola and copy skills into OpenCode |
| `make lint` | Lint `README.md`, `skills/`, and `docs/` |
| `make format` | Format and fix Python with Ruff |
| `make test` | Run pytest |
| `make check` | Lint, test, validate skills, and check the 1500-line file budget |
| `make skills` | List public and private skills |
| `make private` | Create `.opencode/skills/private/` and list the skills there |
| `make act` | Run the GitHub Actions workflow on this machine |
| `make clean` | Remove build and cache files |

### OpenCode

```bash
/duck [TASK]
/scaffold [TASK]
```

`/duck` is read-only. `/scaffold` edits and runs checks. Each command sets the mode with `harness-ctl guard mode` before the task.

### Lola

```bash
uv tool install lola-ai
lola mod add . --name harness-ctl
lola mod update harness-ctl
lola install harness-ctl -a opencode -f .
lola mod add GIT_URL
lola install NAME -a opencode -f
lola mod rm NAME
```

The first four Lola commands belong to this checkout. `make setup` runs them, and so does `make install`. Use the last three for a bundle in another git checkout. Read `docs/lola.md` and `docs/packs.md`.

### Install target

Register the module before you install it. This command selects the assistant and the destination:

```bash
lola install harness-ctl -a ASSISTANT -s SCOPE
```

`-a` names the assistant.

| Assistant |
|---|
| `opencode` |
| `cursor` |
| `claude-code` |
| `copilot-cli` |
| `copilot-vscode` |
| `gemini-cli` |
| `openclaw` |

`-s` names the destination. `project` is the default. It writes the skill files into the current directory. `user` writes them into the home configuration directory for that assistant. A user install accepts no project path.

| Scope | OpenCode path |
|---|---|
| `project` | `.opencode/skills/<name>/SKILL.md` in the current directory |
| `user` | `~/.config/opencode/skills/<name>/SKILL.md` |

```bash
lola install harness-ctl -a opencode -s project
lola install harness-ctl -a opencode -s user
```

The checkout command is `lola install harness-ctl -a opencode -f .`. Use `-f` to overwrite. The final `.` is the directory of this project.

## Skills

Public skills live in `skills/`. Git tracks them. The list is in `skills/README.md`.

Private skills live in `.opencode/skills/private/`. Git ignores that folder. OpenCode reads the folder during a session.

A private skill holds a convention for this machine. Do not copy it into `skills/`.

### Add a private skill

```bash
make private
harness-ctl skills new my-skill --private
```

`make private` creates the private folder when it is missing. `skills new` writes `SKILL.md` in that folder. Edit the new file. Keep the folder name equal to the `name` field.

## Docs

- `docs/architecture.md` is the public design.
- `docs/packs.md` explains skill bundles.
- `docs/lint.md` explains the prose checks.
- `docs/contributing.md` explains a change to this repo.

## License

Apache-2.0. See `LICENSE`.
