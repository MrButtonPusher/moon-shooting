#!/usr/bin/env python3
r"""Check F1-Cube blueprint links and dependency graph.

Validates that every \lean{} target is either a real Lean artifact or a planned
module declared in docs/adr/_governance/phase_gates.json, that every \uses{}
target is a declared blueprint label, and that the dependency graph is acyclic.

Emits reports/f1_cube/P0-blueprint-links.{json,md}. Advisory about planned
targets by default; --strict also fails when a planned target remains unresolved.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BLUEPRINT = ROOT / "docs" / "blueprint" / "blueprint.tex"
GATE_CONFIG = ROOT / "docs" / "adr" / "_governance" / "phase_gates.json"
REPORT_DIR = ROOT / "reports" / "f1_cube"


def report_timestamp() -> str:
    """Reproducible timestamp: SOURCE_DATE_EPOCH, else the tools.lock date."""
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    if epoch:
        return datetime.fromtimestamp(int(epoch), timezone.utc).isoformat(timespec="seconds")
    if ROOT.joinpath("tools.lock").exists():
        date = json.loads(ROOT.joinpath("tools.lock").read_text()).get("generated", "1970-01-01")
        return f"{date}T00:00:00+00:00"
    return "1970-01-01T00:00:00+00:00"

BLOCK = re.compile(
    r"\\begin\{(definition|theorem|lemma)\}\\label\{([^}]+)\}(.*?)\\end\{\1\}",
    re.S,
)
LEAN = re.compile(r"\\lean\{([^}]+)\}")
USES = re.compile(r"\\uses\{([^}]+)\}")


def planned_paths() -> set[str]:
    config = json.loads(GATE_CONFIG.read_text())
    return {
        req["path"]
        for gate in config["gates"]
        for key in ("mathematical", "evidence")
        for req in gate[key]
    }


def declaration_exists(target: str) -> bool:
    leaf = target.split(".")[-1]
    pattern = re.compile(rf"^(theorem|lemma|def|structure)\s+{re.escape(leaf)}\b")
    files = [ROOT / "F1Cube.lean", *sorted((ROOT / "F1Cube").rglob("*.lean"))]
    return any(pattern.search(path.read_text()) for path in files if path.exists())


def find_cycles(graph: dict[str, list[str]]) -> list[list[str]]:
    cycles: list[list[str]] = []
    state: dict[str, int] = {}
    stack: list[str] = []

    def visit(node: str) -> None:
        state[node] = 1
        stack.append(node)
        for nxt in graph.get(node, []):
            if state.get(nxt, 0) == 0:
                visit(nxt)
            elif state.get(nxt) == 1 and nxt in stack:
                cycles.append(stack[stack.index(nxt) :] + [nxt])
        stack.pop()
        state[node] = 2

    for node in graph:
        if state.get(node, 0) == 0:
            visit(node)
    return cycles


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--strict", action="store_true", help="fail while any target is planned")
    args = parser.parse_args()

    text = BLUEPRINT.read_text()
    planned = planned_paths()
    blocks = BLOCK.findall(text)
    labels = {label for _, label, _ in blocks}
    graph: dict[str, list[str]] = {}
    targets: list[dict] = []
    errors: list[str] = []

    for kind, label, body in blocks:
        uses = [item.strip() for item in (USES.search(body).group(1).split(",") if USES.search(body) else []) if item.strip()]
        graph[label] = uses
        for dep in uses:
            if dep not in labels:
                errors.append(f"{label}: \\uses{{{dep}}} is not a declared label")
        lean_targets = [item.strip() for item in LEAN.findall(body)]
        if not lean_targets:
            errors.append(f"{label}: missing \\lean{{}} target")
        for target in lean_targets:
            if target.endswith(".lean") or "/" in target:
                if (ROOT / target).exists():
                    state = "resolved"
                elif target in planned:
                    state = "planned"
                else:
                    state = "unresolved"
                    errors.append(f"{label}: \\lean{{{target}}} is not a file or planned requirement")
            elif declaration_exists(target):
                state = "resolved"
            else:
                state = "unresolved"
                errors.append(f"{label}: declaration \\lean{{{target}}} was not found")
            targets.append({"label": label, "kind": kind, "target": target, "state": state})

    cycles = find_cycles(graph)
    for cycle in cycles:
        errors.append("dependency cycle: " + " -> ".join(cycle))

    checked_at = report_timestamp()
    payload = {
        "schema": "uor/f1-cube-blueprint-links/v1",
        "blueprint": str(BLUEPRINT.relative_to(ROOT)),
        "checked_at": checked_at,
        "labels": sorted(labels),
        "targets": targets,
        "dependencies": graph,
        "cycles": cycles,
        "errors": errors,
        "rh_status": "NOT_EVALUATED",
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "P0-blueprint-links.json").write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# F1-Cube Blueprint Links — Latest",
        "",
        f"**Checked:** {checked_at}  ",
        "**Rule:** resolved targets are real artifacts; planned targets are declared P1/P2 requirements.",
        "",
        "| Label | Kind | \\lean{} target | State |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for item in targets:
        lines.append(
            f"| `{item['label']}` | {item['kind']} | `{item['target']}` | `{item['state']}` |"
        )
    lines.extend(["", "## Errors", ""])
    lines.extend([f"- {error}" for error in errors] if errors else ["None."])
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "- `resolved`: the Lean artifact or declaration exists now.",
            "- `planned`: the target is a declared Phase 1/2 requirement, not yet a proof.",
            "- `unresolved`: broken link; fails the checker.",
            "",
        ]
    )
    (REPORT_DIR / "P0-blueprint-links.md").write_text("\n".join(lines))

    resolved = sum(item["state"] == "resolved" for item in targets)
    planned_count = sum(item["state"] == "planned" for item in targets)
    print(f"blueprint: {len(labels)} labels, {resolved} resolved, {planned_count} planned, {len(errors)} errors")
    for error in errors:
        print(f"FAIL: {error}")
    print(f"Reports: {REPORT_DIR / 'P0-blueprint-links.md'}")
    if errors or (args.strict and planned_count):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
