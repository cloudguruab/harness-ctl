# Skill bundles

A bundle is a git checkout with this layout.

```text
my-bundle/
  plugin.json
  skills/
    one-skill/
      SKILL.md
```

`plugin.json` needs a `name`. `skills/` needs one `SKILL.md`.

Lola adds the checkout and installs the skills. This repo does not copy them.

```bash
lola mod add https://github.com/org/my-bundle.git
lola install my-bundle -a opencode -f
```

Run those commands from the project that needs the skills. Read `docs/lola.md` for this checkout.

Remove a bundle with `lola mod rm my-bundle`.
