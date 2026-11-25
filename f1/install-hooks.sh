#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
mkdir -p "${SCRIPT_DIR}/.githooks"
git -C "${SCRIPT_DIR}" config core.hooksPath .githooks
echo "Installed .githooks for F1 Square repository."
