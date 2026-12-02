# Linter

`harness-ctl lint` reads Markdown and reports a file, a line, and a rule ID. The checks are part of the core. They are not a separate product.

The command skips code fences, frontmatter, and tables.

## Run it

```bash
harness-ctl lint README.md
harness-ctl lint --profile ste skills/
harness-ctl lint --profile slop docs/
harness-ctl lint --profile all --strict
```

An error fails the command. A warning fails the command only with `--strict`.

## Profiles

| Profile | What it checks |
|---|---|
| `ste` | Simplified Technical English |
| `slop` | Predictable AI writing |
| `all` | Both rule sets |

## Rule files

- `src/harness/lint/data/ste.yaml`
- `src/harness/lint/data/slop.yaml`

Add a rule in the data file. The engine reads the file. Do not put the phrase list in Python.

## What it does not do

- It does not rewrite the text.
- It does not score the text. Use `harness-ctl eval` for a score.
- It does not replace a human review.
