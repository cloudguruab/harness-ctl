"""Command line interface."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from harness import __version__
from harness.catalog import packs as pack_catalog
from harness.catalog import skills as skill_catalog
from harness.config import Settings
from harness.errors import HarnessError
from harness.guard import mode, size
from harness.install.opencode import install
from harness.lint import engine, findings, profiles
from harness.log import configure
from harness.text import iter_markdown


def repo_root() -> Path:
    """Find the harness checkout, preferring the current directory."""
    cwd = Path.cwd()
    if (cwd / "skills").exists() and (cwd / "pyproject.toml").exists():
        return cwd
    return Path(__file__).resolve().parents[2]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="harness-ctl",
        description="Control OpenCode from a local checkout. Install skill packs. Lint and eval.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    lint = sub.add_parser("lint", help="lint Markdown prose")
    lint.add_argument("paths", nargs="*", default=["."])
    lint.add_argument("--profile", choices=profiles.available_profiles(), default=None)
    lint.add_argument("--strict", action="store_true", help="fail on warnings too")
    lint.add_argument("--format", choices=["text", "json"], default="text")
    lint.add_argument("--changed", action="store_true", help="lint git-changed files only")
    lint.set_defaults(func=cmd_lint)

    eval_parser = sub.add_parser("eval", help="score and rank model output")
    eval_parser.add_argument("--input", required=True, help="JSON list of {text, scores}")
    eval_parser.set_defaults(func=cmd_eval)

    guard = sub.add_parser("guard", help="enforce size and mode limits")
    guard_sub = guard.add_subparsers(dest="guard", required=True)
    files = guard_sub.add_parser("files", help="check per-file line budgets")
    files.add_argument("--root", default=".")
    files.add_argument("--max", type=int, default=None)
    files.set_defaults(func=cmd_guard_files)
    pr = guard_sub.add_parser("size", help="check a PR diff budget")
    pr.add_argument("--base", default="origin/main")
    pr.add_argument("--max", type=int, default=None)
    pr.set_defaults(func=cmd_guard_size)
    mode_parser = guard_sub.add_parser("mode", help="read or set duck/scaffold mode")
    mode_parser.add_argument("value", nargs="?", choices=mode.MODES)
    mode_parser.add_argument("--check", action="store_true")
    mode_parser.set_defaults(func=cmd_guard_mode)

    skills = sub.add_parser("skills", help="list, validate, or create skills")
    skills_sub = skills.add_subparsers(dest="action", required=True)
    skills_sub.add_parser("list").set_defaults(func=cmd_skills_list)
    skills_sub.add_parser("validate").set_defaults(func=cmd_skills_validate)
    new_skill = skills_sub.add_parser("new")
    new_skill.add_argument("name")
    new_skill.add_argument("--private", action="store_true")
    new_skill.set_defaults(func=cmd_skills_new)

    pack_parser = sub.add_parser("packs", help="register skill-bundle git checkouts")
    pack_sub = pack_parser.add_subparsers(dest="action", required=True)
    add_pack = pack_sub.add_parser("add", help="register a skill-bundle checkout")
    add_pack.add_argument("path")
    add_pack.add_argument("--name")
    add_pack.set_defaults(func=cmd_packs_add)
    pack_sub.add_parser("list", help="list local and registered packs").set_defaults(
        func=cmd_packs_list
    )
    remove_pack = pack_sub.add_parser("remove", help="remove a registered pack")
    remove_pack.add_argument("name")
    remove_pack.set_defaults(func=cmd_packs_remove)
    pack_sub.add_parser("validate", help="check that each pack is a skill bundle").set_defaults(
        func=cmd_packs_validate
    )

    install_parser = sub.add_parser("install", help="copy skills into .opencode/skills")
    install_parser.add_argument("--root", default=".")
    install_parser.set_defaults(func=cmd_install)

    return parser


def _changed_paths() -> list[Path]:
    commands = [
        ["git", "diff", "--name-only", "--diff-filter=ACMR", "HEAD"],
        ["git", "ls-files", "--others", "--exclude-standard"],
    ]
    names: list[str] = []
    for command in commands:
        result = subprocess.run(command, capture_output=True, text=True, check=False)
        if result.returncode == 0:
            names.extend(result.stdout.splitlines())
    return [Path(name) for name in names if name.endswith((".md", ".markdown", ".txt"))]


def cmd_lint(args: argparse.Namespace) -> int:
    settings = Settings.from_env()
    profile = args.profile or settings.profile
    rules = profiles.load(profile)
    paths = _changed_paths() if args.changed else [Path(path) for path in args.paths]
    files = list(iter_markdown(paths))
    if not files:
        print("harness-ctl lint: no Markdown files found")
        return 0
    results: list[findings.Finding] = []
    for path in files:
        results.extend(engine.lint_file(path, rules))
    results.sort(key=lambda item: (item.path, item.line, item.column, item.rule))
    if args.format == "json":
        print(findings.render_json(results))
    else:
        text = findings.render_text(results)
        if text:
            print(text)
        print(findings.summarize(results, len(files)))
    return 1 if findings.has_blocking(results, args.strict) else 0


def cmd_eval(args: argparse.Namespace) -> int:
    from harness.eval import rubric

    result = rubric.run(args.input)
    print(json.dumps(result, indent=2))
    return 0


def cmd_guard_files(args: argparse.Namespace) -> int:
    settings = Settings.from_env()
    maximum = args.max or settings.max_file_lines
    root = Path(args.root).resolve()
    violations = size.file_sizes(root, maximum)
    for item in violations:
        print(f"{item.path}: {item.lines} lines (max {maximum})")
    if violations:
        print(f"{len(violations)} file(s) exceed the {maximum}-line budget")
        return 1
    print(f"all files are within the {maximum}-line budget")
    return 0


def cmd_guard_size(args: argparse.Namespace) -> int:
    settings = Settings.from_env()
    maximum = args.max or settings.max_pr_lines
    total, files = size.pr_size(args.base, maximum, Path.cwd())
    for name, added, deleted in files[:20]:
        print(f"{name}: +{added} -{deleted}")
    if len(files) > 20:
        print(f"... and {len(files) - 20} more file(s)")
    print(f"total changed lines: {total} (max {maximum})")
    if total > maximum:
        print("PR exceeds the budget. Split the change.")
        return 1
    return 0


def cmd_guard_mode(args: argparse.Namespace) -> int:
    root = Path.cwd()
    if args.value:
        mode.set_mode(args.value, root)
    current = mode.get_mode(root)
    if args.check:
        print(current)
    else:
        print(f"mode: {current}")
    return 0


def cmd_skills_list(args: argparse.Namespace) -> int:
    root = repo_root()
    for skill in skill_catalog.discover(root):
        label = "private" if skill.private else "public"
        print(f"{skill.name:40} {label:8} {skill.path}")
    return 0


def cmd_skills_validate(args: argparse.Namespace) -> int:
    root = repo_root()
    errors = skill_catalog.validate(root)
    if errors:
        for error in errors:
            print(error)
        print(f"{len(errors)} skill problem(s)")
        return 1
    print(f"validated {len(skill_catalog.discover(root))} skill(s)")
    return 0


def cmd_skills_new(args: argparse.Namespace) -> int:
    path = skill_catalog.new_skill(repo_root(), args.name, private=args.private)
    print(f"created {path}")
    return 0


def cmd_packs_add(args: argparse.Namespace) -> int:
    root = repo_root()
    target = Path(args.path).expanduser().resolve()
    missing_manifest = not (target / "plugin.json").is_file()
    pack = pack_catalog.add(root, target, name=args.name)
    if missing_manifest:
        print(f"wrote {pack.path / 'plugin.json'}")
    print(f"registered {pack.name} -> {pack.path}")
    result = install(root)
    print(f"installed {result.installed} skill(s) into {result.destination}")
    if result.skipped:
        print(f"skipped {result.skipped} entry(ies) without SKILL.md")
    print("private skills were left untouched")
    return 0


def cmd_packs_list(args: argparse.Namespace) -> int:
    found = pack_catalog.load(repo_root())
    if not found:
        print("no packs")
        return 0
    for pack in found:
        print(f"{pack.name:24} {pack.source:12} {pack.path}")
    return 0


def cmd_packs_remove(args: argparse.Namespace) -> int:
    root = repo_root()
    if not pack_catalog.remove(root, args.name):
        print(f"no pack named {args.name}")
        return 1
    print(f"removed {args.name}")
    result = install(root)
    print(f"installed {result.installed} skill(s) into {result.destination}")
    print("private skills were left untouched")
    return 0


def cmd_packs_validate(args: argparse.Namespace) -> int:
    root = repo_root()
    errors = pack_catalog.validate(root)
    if errors:
        for error in errors:
            print(error)
        return 1
    print(f"validated {len(pack_catalog.load(root))} pack(s)")
    return 0


def cmd_install(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    result = install(root)
    print(f"installed {result.installed} skill(s) into {result.destination}")
    if result.skipped:
        print(f"skipped {result.skipped} entry(ies) without SKILL.md")
    print("private skills were left untouched")
    return 0


def main(argv: list[str] | None = None) -> int:
    configure()
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except HarnessError as exc:
        print(f"harness: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
