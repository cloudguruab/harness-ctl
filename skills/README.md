# Public skills

These skills ship with harness-ctl. Git tracks this folder.

| Skill | Use it for |
|---|---|
| `house-style` | Security, secrets, size, logging, and review rules |
| `python` | Python layout, adapters, and errors |
| `django` | Django layout, models, migrations, and tasks |
| `build-task-context` | Start work in an unfamiliar repo |
| `triage-issue` | Investigate a bug or incident |
| `review-change` | Review a diff |
| `validate-fix` | Prove a change |
| `debug-ci-pipelines` | Trace a CI failure |
| `troubleshoot-kubernetes-deployments` | Diagnose a workload failure |
| `debug-queues-and-consumers` | Trace a queue or consumer |
| `investigate-performance-bottlenecks` | Diagnose latency or throughput |

## Private skills

Private skills do not live in this folder. Put them in `.opencode/skills/private/`. Git ignores that path. OpenCode still reads it.

A private skill holds a team runbook or a local convention. Do not copy one into `skills/`.

Create one with:

```bash
harness-ctl skills new my-skill --private
```
