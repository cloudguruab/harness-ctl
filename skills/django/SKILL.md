---
name: django
description: Use for Django projects. Covers layout detection, split settings, models, migrations, read/write splits, DRF and GraphQL, Celery, checks, testing, and deploy.
---

# Django

## When to use

Load this skill for Django changes. Use `python` for language and adapter rules.
Use `house-style` for security, size, and review rules.

## Detect the layout first

Do not impose a layout on an existing project.

- Find `manage.py` and `DJANGO_SETTINGS_MODULE`.
- Check whether settings are one module or a package.
- Find the app folders and the shared `core` app.
- Find the custom user model. Use `AUTH_USER_MODEL` or the default.
- Find the database router, cache, queue, and storage configuration.
- Read the test command and the CI workflow.
- Record the Django and Python versions.

Keep the detected layout. For a new project, use split settings.

## Settings

Use split settings for a new project:

```text
config/settings/
  __init__.py
  base.py
  local.py
  test.py
  production.py
```

- `base.py` holds shared values.
- `local.py` enables debug and a local database.
- `test.py` uses a fast password hasher and an in-memory or test database.
- `production.py` fails closed on a missing secret and enables security headers.
- Select the module with `DJANGO_SETTINGS_MODULE`. Do not branch on an
  environment name inside `base.py`.

Rules:

- Read `SECRET_KEY` from the environment or a secret manager. Never use a
  fallback key outside `local`.
- Set `DEBUG = False` by default. Parse the value as a boolean.
- Set `ALLOWED_HOSTS` from the environment. Do not use `["*"]` outside `local`.
- Set `SECURE_SSL_REDIRECT`, `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`,
  `SECURE_HSTS_SECONDS`, and `SECURE_PROXY_SSL_HEADER` in production.
- Keep `LOGGING` in settings. Do not import a logging module with `*`.
- Set `CONN_MAX_AGE` and a health check for the database.
- Configure the cache with a timeout and a retry policy.

## Models

- Use abstract mixins for a UUID primary key, timestamps, and soft delete.
- Declare `Meta.indexes` for query paths you actually use.
- Use `UniqueConstraint` with a condition for partial uniqueness.
- Use `TextChoices` for a status field.
- Use `PROTECT` for a reference that must not vanish.
- Set `db_table` only when the name matters.
- Define `__str__`.
- Keep save and delete hooks thin. Delegate to an action or service.

## Migrations

- Run `python manage.py makemigrations --check --dry-run` in CI.
- Review the generated SQL before you merge.
- Keep data migrations in a separate file from schema migrations.
- Never edit a migration that has run in a shared environment.
- Make a destructive change in steps: add, backfill, switch, remove.
- Test the migration on a copy of real shape, not only an empty database.

## Read and write split

- Use a database router when a replica exists.
- Route reads explicitly when the view tolerates replica lag.
- Keep writes on the primary.
- Use `using("default")` when the code must not depend on the router.
- Revalidate inside the transaction before a write.
- Provide a replica mirror in the test settings.

## Transactions

- Wrap a multi-step write in `transaction.atomic`.
- Use `select_for_update` for a read-modify-write race.
- Register side effects with `transaction.on_commit`.
- Do not call a queue, an API, or object storage inside the transaction.
- Make a retried task idempotent.

## DRF and GraphQL

- Validate in a serializer. Do not validate in a view.
- Use `HiddenField(default=CurrentUserDefault())` for the owner.
- Return a validation-error payload with a stable shape.
- Use global IDs for Relay nodes.
- Put permission checks in a permission class.
- Add a throttle to a public write endpoint.
- Memoize enum conversion. Do not rebuild it per request.
- Keep the resolver thin. Call a service.

## Celery

- Pass plain data, not a model instance or queryset.
- Use keyword-only task arguments.
- Retry transient failures with `autoretry_for`, `retry_backoff`, and
  `max_retries`.
- Add `on_failure` for the terminal case.
- Make the task idempotent.
- Batch large fan-out work.
- Test the task with `CELERY_TASK_ALWAYS_EAGER` and with a worker.
- Use `transaction.on_commit` to enqueue after the write commits.

## System checks

Add a `django.core.checks` check for an invariant that must hold in production:

- a required setting is present;
- a secret has no default;
- a storage bucket is configured;
- a security header is enabled.

Register the check in `AppConfig.ready`.

## Testing

- Use `pytest-django`.
- Mark database tests with `@pytest.mark.django_db`.
- Use a settings fixture for overrides.
- Use a fake client for every external service. Select it in the test settings.
- Block network access in the test settings.
- Use `model_bakery` for model fixtures.
- Use `responses` for HTTP fakes.
- Use `MAILERS` with the locmem backend in tests. Do not set the deprecated `EMAIL_BACKEND`.
- Use `freezegun` for time.
- Use a GraphQL or API client fixture for request tests.
- Test a worker task with the eager mode and with a real worker when the broker
  behavior matters.

## Deploy

- Run `python manage.py check --deploy`.
- Run `collectstatic` at build time.
- Run as a non-root user.
- Use a pinned base image.
- Run migrations as a separate job, not in the web start command.
- Use `gunicorn` or an equivalent WSGI server.
- Set a health endpoint.
- Keep static and media storage outside the container.

## Legacy audit

Flag these when you find them:

- one settings module with environment branches;
- `ALLOWED_HOSTS = ["*"]`;
- a secret fallback;
- a committed `.env` or `docker/*.env`;
- `DEBUG` read as a string;
- an applied migration that was edited;
- a queryset passed to a task;
- an external call inside `atomic`;
- a hardcoded host or IP in a deploy script;
- old Django or Python pins with no reason.

## Review checklist

- Does the change preserve the detected layout?
- Is every new setting sourced and validated?
- Is there a migration, and is it reversible?
- Is the transaction boundary correct?
- Is every external call outside the transaction and idempotent?
- Do tests use a fake client and cover the failure path?
- Does `check --deploy` pass?

## Related skills

- `python` for client adapters and module layout.
- `house-style` for secrets, size, and logging.
- `validate-fix` for the verification plan.
