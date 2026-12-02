# What harness-ctl does

harness-ctl is the control repository. You clone it once. You run `make setup`. OpenCode then has an agent, public skills, and the `harness-ctl` command.

The model is not part of this repo. The repo closes the gaps a model cannot close alone.

| Gap | What closes it |
|---|---|
| No execution | the `harness-ctl` command and Make targets |
| No durable state | files in this checkout, skills, and the local pack registry |
| No fresh knowledge | `skills/` and `docs/` |
| No self-check | `harness-ctl lint`, `harness-ctl eval`, pytest, and CI |
| No environment | `make setup`, the virtualenv, pre-commit, and `act` |

## What is in the repo

- One agent, `lesson`, with two modes: `duck` and `scaffold`.
- Eleven public skills.
- A linter. Simplified Technical English checks and AI-writing checks are core behavior, not a separate product.
- A rubric evaluator.
- A local registry of projects you work in.

## What is not in the repo

- Project templates. Start a project from GitHub. Then register the checkout as a pack.
- Private skills. Those stay on your machine.
- Observability. That work is separate.
- A sandbox. See `docs/packs.md` for the later choice.

## Read next

- `docs/architecture.md`
- `docs/contributing.md`
- `docs/lola.md`
- `docs/packs.md`
- `docs/lint.md`
