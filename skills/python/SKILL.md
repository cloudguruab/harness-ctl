---
name: python
description: Use for Python code. Covers module layout, typing, client adapters, declarative bases, services, errors, configuration, logging, CLI scripts, and test seams.
---

# Python

## When to use

Load this skill for Python changes. Use `django` for Django mechanics and
`house-style` for security, size, and review rules.

## Layout and imports

- Group imports: standard library, third party, first party. Let ruff sort them.
- Use absolute imports inside the package.
- Do not use wildcard imports.
- Use `pathlib.Path` for paths.
- Keep one public surface in `__init__.py`. Do not re-export everything.
- Put a capability in one folder. Do not scatter related modules.

## Typing and data shapes

- Type public function boundaries.
- Use `dataclass(frozen=True)` for small value objects.
- Use `collections.abc` types for inputs.
- Do not use a mutable default argument.
- Return a typed result or raise. Do not return a bare `None` for success and
  failure.
- Prefer an explicit enum or `Literal` over a free string.

## Client adapters

Use one folder per capability. The layout follows modsysML.

```text
<capability>/
  __init__.py   # get_client(), public surface
  base.py       # abstract contract
  local.py      # fake, offline, deterministic
  cloud.py      # real client
```

The contract has three methods:

```python
class BaseClient(ABC):
    def id(self) -> str:
        return self.to_string()

    def to_string(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"

    @abstractmethod
    def call_api(self, payload: dict) -> dict:
        ...
```

Load the class through a dotted path. Do not import the cloud client at module
top level when the cloud SDK is optional.

```python
# const.py
CLIENT_CLASS = env("CAPABILITY_CLIENT_CLASS", "pkg.capability.local.LocalClient")

# __init__.py
from importlib import import_module

def get_client() -> BaseClient:
    module_path, _, name = CLIENT_CLASS.rpartition(".")
    return getattr(import_module(module_path), name)()
```

- Set `name` on each client.
- Make the fake behave like the real client for the paths tests use.
- Cache a client only when construction is expensive. Use `functools.lru_cache`
  and call `cache_clear()` in tests.
- Never read secrets in the base class.

## Declarative bases and registries

Follow the os-migrate and modsysML style when a family of resources shares
behavior.

- Declare behavior as class attributes, not as branches in a base method.
- Put shared logic in a generic base method.
- Register subclasses in a `RESOURCE_MAP`.
- Accept partial input in `from_data`. Record problems in `data_errors()` and
  return a list. Do not raise on the first missing field.
- Deep-copy mutable defaults so instances do not share state.
- Guard optional imports. A missing SDK becomes a clear runtime error, not an
  import-time crash.

```python
RESOURCE_MAP: dict[str, type[Resource]] = {}

class Resource:
    resource_type = "base"

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if cls.resource_type != "base":
            RESOURCE_MAP[cls.resource_type] = cls

    @classmethod
    def from_data(cls, data: dict) -> "Resource":
        return cls(**{key: data.get(key) for key in cls.__dataclass_fields__})

    def data_errors(self) -> list[str]:
        return []
```

## Services and actions

- Keep orchestration out of models and views.
- Let a model delegate side effects to an action or service.
- Make the transaction boundary explicit.
- Call external systems after commit, not inside the transaction.
- Pass plain data across the boundary, not a live queryset or session object.

## Errors, retries, and timeouts

- Define a package exception base.
- Raise a specific error with context.
- Catch only what you can handle.
- Do not catch `Exception` and return a default value.
- Set a timeout on every external call.
- Retry transient failures with bounded backoff. Do not retry a validation error.
- Make retried work idempotent.

## Configuration

- Read the environment in one module.
- Fail fast when a required value is missing.
- Parse booleans and integers with a helper.
- Do not use a fallback secret.
- Do not branch on an environment name deep in business logic.

## Logging

- Use `logger = logging.getLogger(__name__)`.
- Use lazy `%s` formatting.
- Use `logger.exception` in an exception handler.
- Log the operation and the outcome, not the whole payload.

## CLI and ops scripts

- Use `argparse` with explicit defaults.
- Read hosts and accounts from flags or environment variables.
- Provide `--dry-run` for anything destructive.
- Return a non-zero exit code on failure.
- Print a short summary at the end.
- Do not hardcode environments, regions, or IP addresses.

## Test seams

- Inject the client into the service.
- Default to the local fake in tests.
- Block network access in the test configuration.
- Clear cached clients between tests.
- Use `freezegun` or an injected clock for time.
- Assert the failure path and the retry decision.

## Legacy audit

Flag these when you find them:

- root logger use;
- secret fallbacks and committed environment files;
- unvalidated environment parsing;
- hardcoded hosts, accounts, or project IDs;
- a client imported directly at module scope with no seam;
- `except Exception: pass`;
- a retry around a non-idempotent write.

## Review checklist

- Does every public boundary have a type?
- Is there one adapter per capability with a working fake?
- Is the transaction boundary explicit?
- Does every external call have a timeout?
- Does a failure raise or return a typed error, not `None`?
- Is configuration parsed once and validated at startup?
- Do tests avoid the network and cover the failure path?

## Related skills

- `django` for models, migrations, and Celery.
- `house-style` for secrets, size, and logging rules.
