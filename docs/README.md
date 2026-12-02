# What harness-ctl does

harness-ctl is the control repository. You clone it once. You run `make setup`. OpenCode then has an agent, public skills, and the `harness-ctl` command.

The model is not part of this repo. The repo closes the gaps a model cannot close alone.

| Gap | What closes it |
|---|---|
| No execution | the `harness-ctl` command and Make targets |
| No durable state | files in this checkout, skills, and the Lola module store |
| No fresh knowledge | `skills/` and `docs/` |
| No self-check | `harness-ctl lint`, `harness-ctl eval`, pytest, and CI |
| No environment | `make setup`, the virtualenv, pre-commit, and `act` |

## What is in the repo

- One agent, `lesson`, with two modes: `duck` and `scaffold`.
- Eleven public skills.
- A linter. Simplified Technical English checks and AI-writing checks are core behavior, not a separate product.
- A rubric evaluator.
- Skill bundles. Lola installs them from git. Read `docs/packs.md`.

## What is not in the repo

- Application source. Keep each application in its own repository.
- Private skills. Those stay on your machine.
- Observability. That work is separate.
- A sandbox. See `docs/architecture.md`. That limit is later work.

## Read next

- `docs/architecture.md`
- `docs/contributing.md`
- `docs/lola.md`
- `docs/packs.md`
- `docs/lint.md`
