# Django backend

Copied from the harness `django-starter` pack with `make new-django`.

## Quickstart

```bash
cp .env.example .env
make install
make migrate
make run
```

The API is at `http://127.0.0.1:8000/api/health/`.
The admin is at `http://127.0.0.1:8000/admin/`.

Create an admin user:

```bash
.venv/bin/python manage.py createsuperuser
```

## Layout

```text
api/
  settings/       split settings: base, local, test, production
  core/           user model, mixins, admin
  db/             example app and health endpoint
  permissions/    reusable DRF permissions
  clients/        capability adapters (base, local, cloud)
```

## Checks

```bash
make check
```

`make check` runs ruff, pytest, a migration check, and Django's deploy check.

## Settings

- `local` uses SQLite when `POSTGRES_HOST` is empty.
- `test` uses an in-memory database and a fast password hasher.
- `production` requires `DJANGO_SECRET_KEY` and `DJANGO_ALLOWED_HOSTS`.

Never commit `.env`. Use `.env.example` for names and safe placeholders.

## Client adapters

The auth client follows the base/local/cloud pattern:

- `base.py` is the contract.
- `local.py` is the offline fake.
- `cloud.py` calls a real service.

Select one with `AUTH_CLIENT_CLASS`. Tests use the local fake.

## Docker

```bash
make docker
```

The container runs as a non-root user and applies migrations before it starts
the web process.
