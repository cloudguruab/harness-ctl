# os-migrate

A reference pack for the os-migrate workflow. The harness does not vendor the
upstream code.

## What this pack is for

Use it when a task involves VM or volume migration, resource mapping, or the
os-migrate module layout. The private skill `validate-vm-migrations` covers the
workflow. This pack points at the upstream source and the conventions it uses.

## Conventions to follow

- Declare behavior as class attributes, not as branches in a base method.
- Put shared logic in a generic base method.
- Register subclasses in a `RESOURCE_MAP`.
- Accept partial input in `from_data`.
- Return problems from `data_errors()` as a list.
- Deep-copy mutable defaults.
- Guard optional imports.

## Install

This pack has no installer. Read the upstream repo when you need the code:

```text
https://github.com/cloudguruab/os-migrate
```
