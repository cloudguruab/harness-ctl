# Architecture

This document is the public design of harness-ctl. It does not describe a private skill, a personal runbook, or a project template.

## Purpose

harness-ctl is a control repository for OpenCode. You clone it once. `make setup` installs the command, the public skills, and the `lesson` agent.

The model is not in this repo. A harness is everything around the model: files, skills, checks, and the command that runs them.

A pack is not in this repo. A pack is a project you already have. You register its path. The project keeps its own history.

## Terms

| Term | Meaning |
|---|---|
| Model | The language model. It returns text. It does not read your disk by itself. |
| Harness | The files and commands around the model. |
| Agent | `lesson`. One primary agent. No subagents. |
| Mode | `duck` or `scaffold`. One mode is active at a time. |
| Skill | A folder with `SKILL.md`. The agent loads one skill for the task. |
| Pack | A registered project directory outside this repo. |
| Check | A command that fails when the change is not ready. |

## Gaps the harness closes

| Gap | What closes it |
|---|---|
| No execution | `harness-ctl` and the Make targets |
| No durable state | This checkout, the skills, and the local pack registry |
| No fresh knowledge | `skills/` and `docs/` |
| No self-check | `harness-ctl lint`, `harness-ctl eval`, pytest, and CI |
| No environment | `make setup`, the virtualenv, pre-commit, and `act` |

## What ships

- `.opencode/agents/lesson.md` is the agent prompt. Commit it. Do not treat it as the user manual.
- `.opencode/commands/duck.md` and `.opencode/commands/scaffold.md` set the mode.
- `skills/` holds the public skills. Git tracks them.
- `src/harness/` holds the command, the linter, the evaluator, the guard, and the registries.
- `docs/` holds the human documents.
- `plugin.json` marks this checkout as a module that Lola can install.

## What does not ship

- Application source. Keep each application in its own repository.
- Project templates. Use the host that already creates a repository from a template.
- Private skills. They stay in `.opencode/skills/private/`. Git ignores that folder.
- A process sandbox. `duck` mode is the current limit. A kernel sandbox is later work.
- An observability service. That work stays in its own project.
- An image registry. Store images only if a later step must publish them.

## Session

The agent works in one sequence. It does not spawn a second agent, and it does not run two workstreams at once.

1. Context. Read repository instructions, entry points, tests, and configuration.
2. Plan. Name the change, the files, the risk, and the check.
3. Build. Load the skill that owns the change. Edit one coherent unit.
4. Validate. Run the project checks. Use the project commands first.
5. Review. Read the diff for correctness, security, tests, and rollback.
6. Record. State what changed, what passed, and what remains unproven.

`/duck` waits for approval after the plan. `/scaffold` states the plan and continues.

A build turn ends with four lines: `Changed`, `Checked`, `Open`, and `Next`.

## Modes

Read `.harness-mode` at the start of a turn. The file is local. Git ignores the harness state folder.

| Mode | Writes files | Commands |
|---|---|---|
| `duck` | No | Read-only commands such as `git status`, `git diff`, and `ls` |
| `scaffold` | Yes | Project checks after each meaningful change |

Set the mode with the command or with `harness-ctl guard mode duck`. The command files in `.opencode/commands/` call that guard before the task.

`duck` also asks before an edit in the agent frontmatter. That ask is a prompt limit, not a kernel limit. Do not describe it as a sandbox.

`scaffold` stops at the first failed check. It keeps one pull request under 500 changed lines. Split the work when the diff grows past that budget.

## Skills

A skill is instructions for one kind of task. The agent loads that skill and leaves the others unloaded.

Public skills have one owner each.

- `house-style` owns secrets, size, and logging.
- `python` owns language and adapter rules.
- `django` owns Django mechanics.
- The operational skills own their workflows.

Other skills link to the owner. They do not copy the rule.

Private skills use the same file shape. OpenCode reads them. They take precedence on the same topic. A public commit does not quote a private skill.

Create a private skill with `harness-ctl skills new <name> --private`. Do not move it into `skills/`.

`harness-ctl install` copies public skills, then pack skills, into `.opencode/skills/`. A core skill name wins. It leaves `private/` in place. It removes a generated skill that is no longer in `skills/` or in a pack.

## Packs

A pack is a skill bundle in a git checkout. It has `plugin.json` and `skills/<name>/SKILL.md`. It is not an application.

```bash
harness-ctl packs add /path/to/skill-bundle
harness-ctl packs list
harness-ctl packs validate
harness-ctl install
```

`add` stores a name and an absolute path in `.harness/packs.json`. Git ignores that file. It does not copy the bundle into this repo. When `plugin.json` is missing, `add` writes it in that checkout. `add` then copies the pack skills into `.opencode/skills/`.

A committed bundle can live at `packs/<name>/`. `packs list` marks it `local`. The core does not import pack code.

## Core commands

| Command | Job |
|---|---|
| `harness-ctl lint` | Report prose problems with a file, a line, and a rule ID |
| `harness-ctl eval` | Score and rank model output from a JSON file |
| `harness-ctl guard files` | Fail when a text file exceeds the line budget |
| `harness-ctl guard size` | Fail when a pull request exceeds the line budget |
| `harness-ctl guard mode` | Read or set `duck` or `scaffold` |
| `harness-ctl skills` | List, validate, or create a skill |
| `harness-ctl packs` | Register a skill-bundle git checkout |
| `harness-ctl install` | Copy core skills and pack skills into `.opencode/skills/` |

`harness` is the same command.

## Lint and eval

Lint and eval are core behavior. They are not a separate product and not a skill you install later.

`harness-ctl lint` reads Markdown. It skips code fences, frontmatter, and tables. Rules live in `src/harness/lint/data/`. The engine reads those files. Do not put a phrase list in Python.

| Profile | Checks |
|---|---|
| `ste` | Sentence shape, banned words, contractions, passive voice |
| `slop` | Predictable AI writing patterns |
| `all` | Both sets |

An error fails the command. A warning fails the command only with `--strict`.

`harness-ctl eval` accepts a JSON list of text and dimension scores. It grades, aggregates, and ranks. The default client is local and offline. A cloud client is optional and fails closed when its key is missing.

## Packaging

Lola can install the public skills into another project. harness-ctl does not import Lola.

Use `make setup` on a fresh clone of this repo. Use `lola install` only when another project needs the same public skills.

Do not generate `lesson` with Lola. The OpenCode target in Lola sets a generated agent to subagent mode. `lesson` is a primary agent. The committed file keeps that mode.

## Trust

- Fail closed on a missing secret. Do not ship a fallback secret.
- Do not commit `.env`, tokens, or private keys.
- Do not commit `.opencode/skills/private/`.
- Do not commit `.harness/packs.json`.
- Do not edit an applied migration in a project you registered.
- Do not run a destructive or production command without an explicit approval.
- Preserve the conventions of the project you are in.

## File map

```text
.opencode/agents/lesson.md     agent prompt
.opencode/commands/            /duck and /scaffold
.opencode/skills/private/      local skills, gitignored
skills/                        public skills
src/harness/cli.py             command entry point
src/harness/lint/              prose checks and rule data
src/harness/eval/              rubric scoring and ranking
src/harness/catalog/           skill discovery and packs
packs/                         committed skill bundles
src/harness/guard/             line budgets and mode
src/harness/install/           copy public skills into OpenCode
docs/                          human documents
```

## Out of scope

A later change must not fold these items into the pack registry.

- Observability of sessions. Build that in its own project.
- A kernel sandbox around the OpenCode process. Add it as a wrapper when that work starts. Do not store the policy inside a pack.
- An image registry. Add one only when a step must publish images.
