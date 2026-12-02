# Packs

A pack is a skill bundle for one kind of work. Put a committed bundle here:

```text
packs/<name>/
  plugin.json
  skills/<skill>/SKILL.md
```

Register a bundle that already lives in another git checkout with `harness-ctl packs add`. Do not copy an application into this folder.

The core does not import pack code.
