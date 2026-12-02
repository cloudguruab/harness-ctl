# containerized-devstack

A pinned clone of an upstream devstack pack. The harness does not vendor the
upstream code because the pinned commit has no license file.

## Pinned commit

```text
a38a2825a14a2065c8dbe27c0515d9018072f98a
```

## Install

```bash
make pack-devstack
```

The script clones the upstream repo into `vendor/` at that commit. `vendor/`
is gitignored. Review the upstream license status before you use the code.

## What it needs

- Podman
- `/dev/kvm`
- an isolated network namespace
- NFS for Cinder
- the pinned `stable/2026.2` release

Re-run the upstream `prep` and `route` steps after a host reboot.
