# Packs

A pack is a skill bundle for one kind of work. Put a committed bundle here:

```text
packs/<name>/
  plugin.json
  skills/<skill>/SKILL.md
```

Register an external git checkout with `harness-ctl packs add`. The command writes `plugin.json` only when the checkout has skills and the manifest is absent. Skills land in `.opencode/skills/`. Do not copy an application into this folder.

The core does not import pack code.
