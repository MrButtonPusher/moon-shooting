#!/usr/bin/env bash
# Validate that the pinned LexLean / PrismPM binaries are present in PATH.
# The verification job is fail-closed: no silent substitution of tool versions.
set -euo pipefail
cd "$(dirname "$0")/.."

python3 - <<'PY'
import re
import shutil
import subprocess
from pathlib import Path

lock = Path("tools.lock").read_text(encoding="utf-8")


def value(key: str) -> str:
    match = re.search(rf'^{re.escape(key)}\s*=\s*"([^"]*)"', lock, re.M)
    if not match:
        raise SystemExit(f"tools.lock missing {key}")
    return match.group(1)


lexlean_version = value("lexlean")
prismpm_version = value("prismpm")
lean_pin = value("lean")
language = value("lexlean_language")
semantics = value("lexlean_semantics")

for tool, needle in (("lexlean", lexlean_version), ("prismpm", prismpm_version)):
    path = shutil.which(tool)
    if path is None:
        raise SystemExit(
            f"missing tool: {tool}; provide pinned {tool} {needle} in PATH (see tools.lock)"
        )
    out = subprocess.check_output([tool, "--version"], text=True)
    if needle not in out:
        raise SystemExit(f"{tool} version mismatch: expected {needle}, got {out.strip()}")
    print(f"{tool}: {needle} OK")

lex_lock = Path("lexlean.lock").read_text(encoding="utf-8")
if f'language = "{language}"' not in lex_lock:
    raise SystemExit(f"lexlean.lock language is not pinned to {language}")
if semantics not in lex_lock:
    raise SystemExit("lexlean.lock compiler semantics does not match tools.lock")
print(f"lexlean language: {language} OK")
print(f"lexlean semantics: {semantics} OK")
print(f"lean pin: {lean_pin} (declared; validated by TS-01)")
PY
