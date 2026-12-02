#!/usr/bin/env bash
set -euo pipefail

PIN="a38a2825a14a2065c8dbe27c0515d9018072f98a"
URL="https://github.com/cloudguruab/containerized-devstack.git"
DEST="$(cd "$(dirname "$0")" && pwd)/vendor"

if [[ -d "$DEST/.git" ]]; then
  echo "Already cloned at $DEST"
  git -C "$DEST" rev-parse HEAD
  exit 0
fi

echo "Cloning containerized-devstack at $PIN"
git clone --depth 1 "$URL" "$DEST"
git -C "$DEST" fetch --depth 1 origin "$PIN"
git -C "$DEST" checkout "$PIN"

echo ""
echo "Pinned commit: $PIN"
echo "Upstream has no LICENSE file at this commit."
echo "Review the license status before you use this code."
