# Packs

A pack is a skill bundle for one kind of work. Put a committed bundle here:

```text
packs/<name>/
  plugin.json
  skills/<skill>/SKILL.md
```

Register an external git checkout with `harness-ctl packs add`. `add` writes `plugin.json` when the file is missing. `add` copies its skills into `.opencode/skills/`. Do not copy an application into this folder.

The core does not import pack code.
