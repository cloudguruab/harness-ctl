# Run CI locally with act

`act` runs GitHub Actions workflows on your machine. It reads
`.github/workflows/` and needs a container runtime.

## Install

macOS:

```bash
brew install act
```

Linux:

```bash
curl -s https://raw.githubusercontent.com/nektos/act/master/install.sh | sudo bash
```

Start Podman or another container runtime before you run `act`.
You do not need Docker Desktop. `scripts/act.sh` uses the Podman socket
when the `docker` command is absent.

## Run this repo's CI

```bash
make act
```

That runs the `pull_request` event for the workflow. To choose a job:

```bash
act pull_request -j lint
act pull_request -j test
act pull_request -j package
```

To list jobs without running them:

```bash
act -l
```

## How `scripts/act.sh` works

The script checks for `act` and a container runtime, then runs the workflow. It passes a
local event file and a small secret file:

```text
.act/event.json
.act/secrets
```

Both are optional. The script creates an empty event file when it is missing.
It never writes real secrets.

## Common problems

| Problem | Fix |
|---|---|
| `act` cannot find a runtime | Start Podman, or start the container daemon. |
| `actions/setup-python` is slow | Pull the image once: `act pull_request -j lint --pull`. |
| A job needs secrets | Add them to `.act/secrets` as `NAME=value`. Keep the file out of git. |
| The runner is the wrong architecture | Add `--container-architecture linux/amd64` on Apple Silicon. |
| The PR-size job fails locally | `act` has no base branch. Run `harness-ctl guard size` directly, or pass `--eventpath .act/event.json`. |

## What `act` does not prove

`act` runs the steps, not GitHub's service. It does not prove:

- runner images match GitHub-hosted runners;
- secrets and permissions match the real repo;
- branch protection or required checks apply;
- scheduled or release events behave the same.

Run the real workflow once after a large CI change.

## The five gaps

CI is the harness's self-verification layer. It checks that the model's output
runs, not just that it looks correct. `act` moves that check onto your machine
so you can catch a failure before you push.
