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

When the checkout has skills and no `plugin.json`, `add` writes `plugin.json` in that checkout. The `name` is `--name`, or the directory name. `add` does not replace an existing `plugin.json`.

`add` then copies pack skills into `.opencode/skills/`. Run `install` again after a skill changes. A core skill with the same name wins. `install` leaves `private/` in place. It removes a generated skill that is no longer in `skills/` or in a pack.

A committed bundle can also live at `packs/<name>/` in this repo. `packs list` shows it as `local`. Do not register that name again.

## Remove

```bash
harness-ctl packs remove my-pack
```

That removes a registered path only. It refreshes `.opencode/skills/` so those skills leave the generated folder. Delete a local `packs/<name>/` folder to remove a committed bundle. Run `install` after that delete.
