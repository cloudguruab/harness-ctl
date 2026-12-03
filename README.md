
<img width="1435" height="251" alt="Screenshot 2026-12-02 at 6 50 08 PM" src="https://github.com/user-attachments/assets/f6ccc161-2b79-4b50-b4f8-17c558120922" />



## Getting started
harness-ctl is a skills template for sandboxed coding agents. It holds the agent, skills, and checks.

Install Lola, clone this repo, and run setup.

```bash
uv tool install lola-ai
git clone https://github.com/cloudguruab/harness-ctl.git
cd harness-ctl
make setup
opencode
```

`make setup` links `harness-ctl` into `~/.local/bin`. Open a new terminal if that directory was not already on your `PATH`.

In OpenCode, select the `harness-ctl` agent. The `/duck` command reads the repo and traces the problem. The `/scaffold` command edits files and runs the project checks.

From another project, install the module that `make setup` registered:

```bash
lola install harness-ctl -a opencode -f . --post-install scripts/install-agent.sh
```

## Modes

Use a command to set the mode. The same modes work inside the `harness-ctl` agent.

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
harness-ctl skills new NAME
```

`lint` reads Markdown. The default profile is `all`. `--strict` fails on a warning. `--changed` reads files that git shows as new or edited. `--format json` prints the findings as JSON.

`eval` grades a JSON file you write. Read `docs/lint.md` for the file shape.

`guard files` defaults to 1500 lines. `guard size` defaults to 500 changed lines against `origin/main`. `guard mode` with no value prints the current mode. `--check` prints `duck` or `scaffold`.

`skills new` writes `skills/<name>/SKILL.md`.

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
| `make skills` | List the skills in `skills/` |
| `make act` | Run the GitHub Actions workflow on this machine |
| `make clean` | Remove build and cache files |

### OpenCode

```bash
/duck [TASK]
/scaffold [TASK]
```

`/duck` is read-only. `/scaffold` edits and runs checks. Each command sets the mode with `harness-ctl guard mode` before the task.

<img width="693" height="710" alt="image" src="https://github.com/user-attachments/assets/b050d3d1-b2d5-4cc7-bdc5-27c044b256aa" />


### Lola

```bash
uv tool install lola-ai
lola mod add . --name harness-ctl
lola mod update harness-ctl
lola install harness-ctl -a opencode -f . --post-install scripts/install-agent.sh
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
lola install harness-ctl -a opencode -s project --post-install scripts/install-agent.sh
lola install harness-ctl -a opencode -s user --post-install scripts/install-agent.sh
```

The checkout command is `lola install harness-ctl -a opencode -f . --post-install scripts/install-agent.sh`. Use `-f` to overwrite. The final `.` is the directory of this project. `--post-install` copies the primary agent.

### Remove

`lola uninstall` deletes the skills, the slash commands, and the instructions it recorded. The agent file stays. The next install copies the current agent over that file.

Run this in the project you want to clear:

```bash
lola uninstall harness-ctl -a opencode -f .
rm -f .opencode/agents/harness-ctl.md
```

Pass a project path to remove one install. Omit the path to remove every recorded install.

Write the current module again with:

```bash
lola mod update harness-ctl
lola install harness-ctl -a opencode -f . --post-install scripts/install-agent.sh
```

`lola mod rm harness-ctl -f` deletes the registered copy. It leaves this git checkout in place. Register the module again before the next install.

## Skills

Skills live in `skills/`. Git tracks them. The list is in `skills/README.md`.

## Docs

- `docs/architecture.md` is the public design.
- `docs/packs.md` explains skill bundles.
- `docs/lint.md` explains the prose checks.
- `docs/contributing.md` explains a change to this repo.

## License

Apache-2.0. See `LICENSE`.
