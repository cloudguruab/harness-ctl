#!/usr/bin/env bash
set -euo pipefail

if ! command -v act >/dev/null 2>&1; then
  echo "act is not installed."
  echo "Install it: brew install act"
  echo "Docs: docs/devel/ci-with-act.md"
  exit 1
fi

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$ROOT/.act"

# act calls the docker CLI. On a Podman host, provide a local shim and the
# Podman socket. This does not install Docker Desktop.
if ! command -v docker >/dev/null 2>&1; then
  if ! command -v podman >/dev/null 2>&1 || ! podman info >/dev/null 2>&1; then
    echo "No container runtime is running. Start Podman, or install a container runtime."
    exit 1
  fi
  mkdir -p "$ROOT/.act/bin"
  cat > "$ROOT/.act/bin/docker" <<'EOF'
#!/usr/bin/env bash
exec podman "$@"
EOF
  chmod +x "$ROOT/.act/bin/docker"
  export PATH="$ROOT/.act/bin:$PATH"
  sock="$(podman machine inspect --format '{{.ConnectionInfo.PodmanSocket.Path}}')"
  export DOCKER_HOST="unix://${sock}"
elif ! docker info >/dev/null 2>&1; then
  echo "The docker CLI is installed, but the daemon is not running."
  exit 1
fi

if [[ ! -f "$ROOT/.act/event.json" ]]; then
  printf '{}\n' > "$ROOT/.act/event.json"
fi

cd "$ROOT"
act pull_request --eventpath .act/event.json "$@"
