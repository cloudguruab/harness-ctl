# Packs

A pack is an optional skill bundle. It is a git checkout, not an application and not a template.

## Bundle layout

```text
my-pack/
  plugin.json
  skills/
    one-skill/
      SKILL.md
```

`plugin.json` needs a `name`. `skills/` needs at least one `SKILL.md`. The core does not import pack code.

## Register a checkout

```bash
harness-ctl packs add /path/to/my-pack
harness-ctl packs list
harness-ctl packs validate
harness-ctl install
```

`add` stores a name and an absolute path in `.harness/packs.json`. Git ignores that file. It does not copy the bundle into this repo.

A committed bundle can also live at `packs/<name>/` in this repo. `packs list` shows it as `local`. Do not register that name again.

`install` copies pack skills into `.opencode/skills/`. A core skill with the same name wins.

## Remove

```bash
harness-ctl packs remove my-pack
```

That removes a registered path only. Delete a local `packs/<name>/` folder to remove a committed bundle.
