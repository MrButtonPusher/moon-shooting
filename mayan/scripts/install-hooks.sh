#!/usr/bin/env bash
# Wire MAYA-MVG git hooks without touching a parent repository.
set -euo pipefail
cd "$(dirname "$0")/.."

ROOT="$(pwd -P)"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "install-hooks: no git repository here; run 'git init -b main' first" >&2
  exit 1
fi

TOP="$(git rev-parse --show-toplevel)"
if [ "$TOP" != "$ROOT" ]; then
  echo "install-hooks: refusing to configure parent repository ($TOP)" >&2
  echo "install-hooks: initialize the repository inside $ROOT first" >&2
  exit 1
fi

chmod +x .githooks/pre-commit
git config core.hooksPath .githooks

echo "install-hooks: core.hooksPath=$(git config --get core.hooksPath)"
echo "install-hooks: pre-commit=$(test -x .githooks/pre-commit && echo executable || echo missing)"
