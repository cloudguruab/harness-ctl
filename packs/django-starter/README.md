# django-starter

A corrected Django backend template.

## What you get

`templates/backend/` is a ready-to-copy Django project:

- split settings: `base`, `local`, `test`, `production`;
- a custom user model with a UUID primary key;
- timestamp and soft-delete mixins;
- a client adapter with a local fake and a cloud client;
- a health endpoint;
- a non-root Dockerfile and a Compose file;
- a CI workflow with lint, tests, a migration check, and a deploy check.

## How to use it

From the harness root:

```bash
make new-django NAME=myapp
cd myapp/backend
cp .env.example .env
make install
```

`make new-django` creates the folder and copies `templates/backend` into it.
It does not render templates or rename the package. The package name is `api`.
Rename the `api/` folder and its references if you want a different name.

## What this pack does not do

- It does not run Django.
- It does not install dependencies.
- It does not talk to a database.
- It does not import harness core code, and the core does not import it.

## Corrections from django-tmp

| Original | This template |
|---|---|
| One settings module with environment branches | Split settings, selected by `DJANGO_SETTINGS_MODULE` |
| `ALLOWED_HOSTS = ["*"]` | Environment-driven, fail closed in production |
| Optional `SECRET_KEY` | Required in production |
| `DEBUG` read as a string | Parsed as a boolean |
| Wildcard logging import | A `LOGGING` dict in settings |
| Example views that call undefined clients | A working health endpoint and a client adapter |
| Heroku-only deploy notes | Non-root Docker, a migration step, GitHub Actions |
| Committed `.env` | `.env.example` only |
