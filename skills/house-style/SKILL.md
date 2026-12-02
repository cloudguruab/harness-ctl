---
name: house-style
description: Use for any code or configuration change. Covers security, secrets, PR size, logging, transactions, dependencies, and the review checklist.
---

# House style

## When to use

Load this skill for every change. It owns the rules that cross languages and
frameworks. The `python` and `django` skills own their platform details.

## Principles

- Preserve the conventions of the repository you are in. Read first, then edit.
- Make the smallest correct change. A rewrite needs a reason.
- Separate facts from hypotheses. Mark an unknown as unknown.
- Leave the code easier to test than you found it.
- Prefer boring, explicit code over clever code.

## Change size

- Keep each pull request under 500 changed lines.
- Split a migration from a feature.
- Split a refactor from a behavior change.
- Split documentation from code when the diff is large.
- Run `harness guard size --base origin/main` before you push.

## Security and secrets

- Fail closed. A missing secret stops startup.
- Never use a fallback secret, default password, or development key in
  production code.
- Never commit `.env`, `docker/*.env`, tokens, private keys, or service account
  files.
- Commit `.env.example` with names and safe placeholders only.
- Read secrets from the environment or a secret manager.
- Apply least privilege to tokens, roles, and service accounts.
- Redact secrets and personal data from logs and error messages.
- Run `gitleaks` before you push.

## Configuration

- Keep one typed configuration surface.
- Parse booleans and integers explicitly. `os.environ.get("DEBUG", False)` returns
  a string, and a non-empty string is truthy.
- Validate required values at startup.
- Put environment-specific values in environment variables, not in branches in
  the code.
- Keep one source of truth for a value. Do not duplicate it in code and config.

## External calls

- Set an explicit timeout on every network call.
- Retry only transient failures: timeouts, connection resets, and 5xx responses.
- Do not retry validation errors, auth failures, or 4xx responses.
- Use bounded retries with backoff and jitter.
- Never return `None` to signal success after a failed call.
- Log the operation, the target, and the outcome without secrets.

## Transactions and side effects

- Do not perform network calls inside an open database transaction.
- Register side effects with `transaction.on_commit`.
- Make retried work idempotent.
- Use a unique constraint or a lock for a race, not a check-then-write.
- Revalidate state inside the transaction before you write.

## Logging

- Use a module logger, not the root logger.
- Use lazy formatting: `logger.info("user %s", user_id)`.
- Use `logger.exception` inside an exception handler.
- Include a correlation or request ID when one exists.
- Never log secrets, tokens, passwords, or full request bodies with credentials.
- Log at the boundary: input, external call, and outcome.

## Tests

- Inject adapters. Do not reach the network in a unit test.
- Provide a fake client and make it the default in tests.
- Block network access in the test settings.
- Assert failure paths, not only the happy path.
- Use a fixed clock for time-dependent behavior.
- Clear client caches between tests.
- Test the smallest observable behavior.

## Dependencies

- Pin application dependencies.
- Do not add an unexplained fork.
- Keep a lockfile for applications.
- Remove a dependency when the standard library covers the need.
- Check the license before you vendor code.
- Keep generated artifacts out of review unless the repo expects them.

## Ops and scripts

- Read hosts, projects, and regions from flags or environment variables.
- Never hardcode an environment, account, or IP address in a reusable script.
- Provide a dry-run mode for anything destructive.
- Clean up resources on success and on failure.
- Make the script safe to run twice.

## Review checklist

- Correctness: does the change do what it claims for valid and invalid input?
- Security: any new secret, permission, injection path, or data exposure?
- Data: any migration, backfill, or destructive change? Is it reversible?
- Failure: what happens on timeout, retry, partial failure, or duplicate call?
- Observability: can an operator see the new path fail?
- Tests: do they cover the risk, not just the line?
- Size: is the diff under 500 lines and focused?
- Rollback: can the change be reverted without data loss?

## Related skills

- `python` for language and adapter conventions.
- `django` for models, migrations, and Celery.
- `review-change` for a structured review.
