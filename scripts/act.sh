#!/usr/bin/env bash
set -euo pipefail

if ! command -v act >/dev/null 2>&1; then
  echo "act is not installed."
  echo "Install it: brew install act"
  echo "Docs: docs/devel/ci-with-act.md"
  exit 1
fi

if ! docker info >/dev/null 2>&1; then
  echo "Docker is not running. Start Docker and try again."
  exit 1
fi

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$ROOT/.act"

if [[ ! -f "$ROOT/.act/event.json" ]]; then
  printf '{}\n' > "$ROOT/.act/event.json"
fi

cd "$ROOT"
act pull_request --eventpath .act/event.json "$@"
