# harness-ctl hello, world!
[![python](https://img.shields.io/pypi/pyversions/3)](https://www.python.org/downloads/)

A learning-oriented OpenCode harness. It gives a model skills, tools, guardrails, and a place to work.

Clone it, run one command, and OpenCode is configured.

## Quickstart

```bash
git clone https://github.com/cloudguruab/harness.git
cd harness
make setup
opencode
```

Then pick a mode:

| Command | Mode | What it does |
|---|---|---|
| `/duck` | Guided | Reads, explains, and asks. It does not edit files. |
| `/scaffold` | Build | Plans, creates, and verifies. It edits files. |

The same two modes are available from the `lesson` agent without the commands.

## What you get

- **One agent** with two modes, so the workflow stays sequential and easy to follow.
- **Eleven public skills** for house style, Python, Django, and common operations work.
- **A private skill folder** for anything you do not want to publish.
- **A linter** for Simplified Technical English (STE100) and AI-writing tells.
- **A rubric evaluator** for scoring and ranking model output.
- **A Django backend template** you can copy with one command.
- **Packs** that add optional capabilities without changing the core.

## Everyday commands

Run these from the repo root.

```bash
make setup                 # create .venv, install, configure OpenCode
make check                 # lint, test, and validate skills
make lint                  # harness lint --profile all
make test                  # pytest
make new-django NAME=myapp # copy the Django backend template to ./myapp/backend
make skills                # list discovered skills
make private               # show the private skill folder
make act                   # run the CI workflow locally with act
```

Use the CLI directly when you want more control:

```bash
harness lint --profile all README.md skills/
harness lint --profile ste --changed
harness skills validate
harness guard size --base origin/main
harness eval --input scores.json
```

## Modes

### `/duck`

Use duck mode to learn.

- The agent reads the repo, traces the code, and explains what it finds.
- It asks before any change.
- It runs read-only commands.
- It points at the skill it used, so you can read the same rule.

### `/scaffold`

Use scaffold mode to build.

- The agent follows the stages: context, plan, build, validate, review.
- It creates files and runs the project checks.
- It keeps every change under the 500-line budget.
- It stops when a check fails and explains why.

## The five gaps

The harness follows a simple rule: everything that is not the model is the harness. A raw model cannot execute, remember, learn, verify, or set up an environment. Each part of this repo closes one gap.

| Gap | What closes it here |
|---|---|
| No execution | `harness` CLI, `scaffold`, `install`, tools |
| No durable state | repo files, skills, packs, private folder |
| No fresh knowledge | `skills/`, `docs/`, linter rules, pack catalog |
| No self-verification | `harness lint`, `harness eval`, `guard`, pytest, CI |
| No environment | `make setup`, venv, pre-commit, `act`, devstack pack |

## Private skills

Put your own skills in `.opencode/skills/private/`. Git ignores that folder. OpenCode reads it.

```bash
make private
```

A private skill is a folder with a `SKILL.md` file:

```text
.opencode/skills/private/
  internal-runbook/
    SKILL.md
```

Use private skills for team-specific runbooks, internal conventions, and notes that should not ship to other users. The repo never commits them.

## STE100 and slop lint

`harness lint` reads prose and reports problems with a file, line, and rule ID.

```bash
harness lint README.md
harness lint --profile ste skills/
harness lint --profile slop --strict docs/
```

Two rule sets:

- **STE100** keeps instructions unambiguous. It flags long sentences, passive voice, banned words, contractions, ambiguous obligations, and dangling conjunctions.
- **slop** removes predictable AI writing. It flags filler phrases, em dashes, adverb padding, binary contrasts, and vague declaratives.

Profiles: `ste`, `slop`, `all`. Errors fail the command. Warnings fail only with `--strict`.

## Start a Django backend

```bash
make new-django NAME=myapp
cd myapp/backend
cp .env.example .env
make install
make migrate
make run
```

`make new-django` copies `packs/django-starter/templates/backend` into
`./myapp/backend`. It does not render or rename anything. The copy uses split
settings, a non-root container, a custom user model, a client-adapter example,
and a health endpoint. It is a corrected version of the `django-tmp/backend`
layout, not a byte-for-byte copy.

## Packs

A pack adds capability without touching the core.

| Pack | What it adds | Install |
|---|---|---|
| `django-starter` | Django backend template and scaffolder | Built in |
| `containerized-devstack` | Podman-based OpenStack devstack | `make pack-devstack` |
| `os-migrate` | Migration workflow skills | Optional |

Each pack has its own `plugin.json`. The core never imports pack code.

## Docs

- `docs/devel/ci-with-act.md` — run CI on your machine with `act`
- `docs/devel/layout.md` — repo layout and design rules
- `docs/ste100.md` — what the linter checks and why

## Contributing

- Keep pull requests under 500 changed lines.
- Run `make check` before you push.
- Do not commit secrets, `.env` files, or private skills.
- Preserve local conventions in the repo you are working in.

## License

Apache-2.0. See `LICENSE`, `NOTICE`, and `THIRD_PARTY_NOTICES.md`.
