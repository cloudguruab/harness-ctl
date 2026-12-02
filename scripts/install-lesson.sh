#!/usr/bin/env bash
# Copy the primary agent after Lola writes assistant files.
set -euo pipefail

if [[ "${LOLA_ASSISTANT:-}" != "opencode" ]]; then
  exit 0
fi

module_path="${LOLA_MODULE_PATH:?LOLA_MODULE_PATH is required}"
source="${module_path}/dev.getlola/agents/lesson.md"

if [[ "${LOLA_SCOPE:-project}" == "user" ]]; then
  config_home="${XDG_CONFIG_HOME:-${HOME}/.config}"
  dest_dir="${config_home}/opencode/agents"
else
  project="${LOLA_PROJECT_PATH:?LOLA_PROJECT_PATH is required}"
  dest_dir="${project}/.opencode/agents"
fi

mkdir -p "${dest_dir}"
cp "${source}" "${dest_dir}/lesson.md"
