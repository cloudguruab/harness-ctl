#!/usr/bin/env bash
# Register this checkout with Lola and install its skills for OpenCode.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"

if ! command -v lola >/dev/null 2>&1; then
  echo "Lola is not on PATH."
  echo "Install it with: uv tool install lola-ai"
  exit 1
fi

lola_home="${LOLA_HOME:-$HOME/.lola}"
if [[ -d "$lola_home/modules/harness-ctl" ]]; then
  lola mod update harness-ctl
else
  lola mod add . --name harness-ctl
fi

lola install harness-ctl -a opencode -f . --post-install scripts/install-lesson.sh
