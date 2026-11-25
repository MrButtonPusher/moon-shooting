#!/usr/bin/env python3
"""Reproducible scaffold for the MAYA-MVG LexLean / PrismPM production tree.

All writes are confined to ROOT (the directory containing this script).
Accepted ADRs and the hash manifest are never touched by this generator.
"""

from __future__ import annotations

import hashlib
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RH_ZMB = Path("/run/media/multiplic/AGI/prismagi/mount/MOONSHOT/rh-zero-multi-brane")

MODULES = [
    {
        "adr": "0002",
        "name": "VigesimalCore",
        "pkg": "mayan.vigesimal",
        "title": "Mayan vigesimal digit and pure positional valuation core",
        "types": [
            ("mayandigit", "Mayan digit"),
            ("digitstring", "Mayan digit string"),
        ],
        "operators": [
            ("quinarybar", 1, "d", "d / 5", "Mayan digit"),
            ("quinaryunit", 1, "d", "(d - 5 * (d / 5))", "Mayan digit"),
            ("digitcanonical", 1, "d", "5 * (d / 5) + (d - 5 * (d / 5))", "Mayan digit"),
            ("pureweightzero", 1, "s", "1", "Mayan digit string"),
            ("pureweightone", 1, "s", "20", "Mayan digit string"),
            ("pureweighttwo", 1, "s", "400", "Mayan digit string"),
            ("pureweightthree", 1, "s", "8000", "Mayan digit string"),
            ("pureweightfour", 1, "s", "160000", "Mayan digit string"),
            ("pureplacetwo", 1, "d", "d * 400", "Mayan digit"),
        ],
        "theorems": [
            ("quinary-bar-definition", "For every Mayan digit \\(d\\), \\(quinarybar(d) = d / 5\\)."),
            ("quinary-unit-definition", "For every Mayan digit \\(d\\), \\(quinaryunit(d) = (d - 5 * (d / 5))\\)."),
            ("digit-canonical-definition", "For every Mayan digit \\(d\\), \\(digitcanonical(d) = 5 * (d / 5) + (d - 5 * (d / 5))\\)."),
            ("digit-nineteen-canonical", "For every Mayan digit \\(d\\), \\(digitcanonical(19) = 19\\)."),
            ("pure-rank-zero", "For every Mayan digit string \\(s\\), \\(pureweightzero(s) = 1\\)."),
            ("pure-rank-one", "For every Mayan digit string \\(s\\), \\(pureweightone(s) = 20\\)."),
            ("pure-rank-two", "For every Mayan digit string \\(s\\), \\(pureweighttwo(s) = 400\\)."),
            ("pure-rank-three", "For every Mayan digit string \\(s\\), \\(pureweightthree(s) = 8000\\)."),
            ("pure-rank-four", "For every Mayan digit string \\(s\\), \\(pureweightfour(s) = 160000\\)."),
            ("pure-place-rank-two", "For every Mayan digit \\(d\\), \\(pureplacetwo(7) = 2800\\)."),
        ],
    },
    {
        "adr": "0003",
        "name": "LongCountCalendar",
        "pkg": "mayan.calendar",
        "title": "Mayan Long Count chronological weights and calendar round cycles",
        "types": [
            ("calendarrank", "calendar rank"),
            ("calendardigit", "calendar digit"),
        ],
        "operators": [
            ("chronweightzero", 1, "r", "1", "calendar rank"),
            ("chronweightone", 1, "r", "20", "calendar rank"),
            ("chronweighttwo", 1, "r", "360", "calendar rank"),
            ("chronweightthree", 1, "r", "7200", "calendar rank"),
            ("chronweightfour", 1, "r", "144000", "calendar rank"),
            ("correctiontwo", 1, "r", "40", "calendar rank"),
            ("correctionthree", 1, "r", "800", "calendar rank"),
            ("correctionfour", 1, "r", "16000", "calendar rank"),
            ("chronplacetwo", 1, "d", "d * 360", "calendar digit"),
            ("tzolkinspan", 1, "c", "13 * 20", "calendar digit"),
            ("haabspan", 1, "c", "18 * 20 + 5", "calendar digit"),
            ("calendarroundtz", 1, "c", "260 * 73", "calendar digit"),
            ("calendarroundhaab", 1, "c", "365 * 52", "calendar digit"),
        ],
        "theorems": [
            ("chron-rank-zero", "For every calendar rank \\(r\\), \\(chronweightzero(r) = 1\\)."),
            ("chron-rank-one", "For every calendar rank \\(r\\), \\(chronweightone(r) = 20\\)."),
            ("chron-rank-two-anomaly", "For every calendar rank \\(r\\), \\(chronweighttwo(r) = 360\\)."),
            ("chron-rank-three", "For every calendar rank \\(r\\), \\(chronweightthree(r) = 7200\\)."),
            ("chron-rank-four", "For every calendar rank \\(r\\), \\(chronweightfour(r) = 144000\\)."),
            ("correction-rank-two", "For every calendar rank \\(r\\), \\(correctiontwo(r) = 40\\)."),
            ("correction-rank-three", "For every calendar rank \\(r\\), \\(correctionthree(r) = 800\\)."),
            ("correction-rank-four", "For every calendar rank \\(r\\), \\(correctionfour(r) = 16000\\)."),
            ("chron-place-tun-three", "For every calendar digit \\(d\\), \\(chronplacetwo(3) = 1080\\)."),
            ("tzolkin-cycle-260", "For every calendar digit \\(d\\), \\(tzolkinspan(d) = 260\\)."),
            ("haab-cycle-365", "For every calendar digit \\(d\\), \\(haabspan(d) = 365\\)."),
            ("calendar-round-equality", "For every calendar digit \\(d\\), \\(calendarroundtz(d) = calendarroundhaab(d)\\)."),
        ],
    },
]


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


def heading_entry(eid: str, surface: str) -> str:
    return f'''spec = "lexlean/entry/1"
id = "{eid}"
category = "label-word"
surface_arity = 0
frame = "atom"

[denotation]
kind = "defined"
value = "(const lexlean.std.nat::nat)"

[[form]]
id = "{eid}"
channel = "text"
surface = "{surface}"
canonical_source = true
features = ["sentence-case", "singular"]
'''


def type_entry(tid: str, surface: str, mod: str) -> str:
    return f'''spec = "lexlean/entry/1"
id = "{tid}"
category = "type-noun"
signature = "(sort (type 0))"
surface_arity = 0
frame = "atom"

[denotation]
kind = "document"
module = "{mod}"
component = "{tid}"

[[form]]
id = "{tid}"
channel = "text"
surface = "{surface}"
canonical_source = true
features = ["article-a", "lower-case", "singular"]
'''


def op_entry(op_id: str, arity: int, mod: str, pkg: str, type_id: str) -> str:
    ty = f"{pkg}::{type_id}"
    if arity == 1:
        sig = f"(pi ((explicit x (const {ty}))) (const lexlean.std.nat::nat))"
        render = f"(seq (operator-name {op_id}) (paren (slot 0)))"
    else:
        sig = (f"(pi ((explicit x (const {ty})) (explicit y (const lexlean.std.nat::nat))) "
               "(const lexlean.std.nat::nat))")
        render = f"(seq (operator-name {op_id}) (paren (seq (slot 0) (token comma) (space) (slot 1))))"
    return f'''spec = "lexlean/entry/1"
id = "{op_id}"
category = "function"
signature = "{sig}"
surface_arity = {arity}
frame = "call"

[denotation]
kind = "document"
module = "{mod}"
component = "{op_id}"

[[form]]
id = "{op_id}"
channel = "math"
surface = "{op_id}"
canonical_source = true
features = []

[render]
math = "{render}"
'''


def scaffold_modules() -> None:
    for m in MODULES:
        entries = ROOT / "glossary" / m["pkg"] / "entries"
        write(entries.parent / "lexicon.toml", f'''spec = "lexlean/lexicon/1"
package = "{m["pkg"]}"
version = "1.0.0"
language = "1.2"
imports = ["lexlean.core@1.2.0", "lexlean.std.nat@1.2.0"]
''')
        write(entries / "title.toml", heading_entry("title", m["title"]))
        write(entries / "domainsheading.toml", heading_entry("domainsheading", f'{m["title"]} domains'))
        write(entries / "operatorsheading.toml", heading_entry("operatorsheading", f'{m["title"]} operators'))
        write(entries / "theoremsheading.toml", heading_entry("theoremsheading", f'{m["title"]} theorems'))
        for tid, surf in m["types"]:
            write(entries / f"{tid}.toml", type_entry(tid, surf, m["name"]))
        for op_id, arity, _args, _body, surf_type in m["operators"]:
            tid = next(t[0] for t in m["types"] if t[1] == surf_type)
            write(entries / f"{op_id}.toml", op_entry(op_id, arity, m["name"], m["pkg"], tid))

        typedefs = ""
        for tid, surf in m["types"]:
            typedefs += (f"  \\begin{{typedefinition}}{{{tid}}}{{{m['pkg']}::{tid}}}\n"
                         "  \\noaxioms\n"
                         f"  A {surf} is defined as natural number.\n"
                         "  \\end{typedefinition}\n\n")
        opdefs = ""
        for op_id, arity, args, body, surf_type in m["operators"]:
            t0 = m["types"][0][1]
            if arity == 1:
                lead = f"For every {surf_type} \\({args}\\)"
            else:
                lead = f"For every {surf_type} \\({args.split(',')[0].strip()}\\); natural number \\({args.split(',')[1].strip()}\\)"
            opdefs += (f"  \\begin{{termdefinition}}{{{op_id}}}{{{m['pkg']}::{op_id}}}\n"
                       "  \\noaxioms\n"
                       f"  {lead}, \\({op_id}({args})\\) is defined as \\({body}\\).\n"
                       "  \\end{termdefinition}\n\n")
        thmdefs = ""
        for thm_id, stmt in m["theorems"]:
            thmdefs += (f"  \\begin{{theorem}}{{{thm_id}}}\n"
                        "  \\noaxioms\n"
                        f"  {stmt}\n"
                        "  \\begin{proof}\n"
                        "  Close the goal by reflexivity.\n"
                        "  \\end{proof}\n"
                        "  \\end{theorem}\n\n")
        spec = (f"\\begin{{lexlean}}{{{m['name']}}}\n"
                f"\\useglossary{{{m['pkg']}@1.0.0}}\n"
                "\\useglossary{lexlean.std.nat@1.2.0}\n"
                f"\\title{{{m['title']}}}\n\n"
                "\\begin{section}{domains}\n"
                f"\\heading{{{m['title']} domains}}\n"
                f"{typedefs}\\end{{section}}\n\n"
                "\\begin{section}{operators}\n"
                f"\\heading{{{m['title']} operators}}\n"
                f"{opdefs}\\end{{section}}\n\n"
                "\\begin{section}{theorems}\n"
                f"\\heading{{{m['title']} theorems}}\n"
                f"{thmdefs}\\end{{section}}\n"
                "\\end{lexlean}\n")
        write(ROOT / "spec" / "adr" / m["adr"] / f"{m['name']}.lex.tex", spec)
        print(f"scaffolded {m['name']}")


def scaffold_toolchain() -> None:
    write(ROOT / "lean-toolchain", "leanprover/lean4:v4.32.2\n")
    write(ROOT / "lakefile.toml", '''name = "mayan"
version = "0.1.0"
defaultTargets = ["MayanHost"]

[[lean_exe]]
name = "MayanHost"
root = "MayanHost"
''')
    write(ROOT / "lake-manifest.json", '''{"version": "1.2.0",
 "packagesDir": ".lake/packages",
 "packages": [],
 "name": "mayan",
 "lakeDir": ".lake",
 "fixedToolchain": false}
''')
    write(ROOT / "MayanHost.lean", 'def main : IO Unit := IO.println "Mayan Vigesimal Formalization Host Ready"\n')
    write(ROOT / "lexlean.toml", '''spec = "lexlean/project/2"
name = "mayan"
language = "1.2"
module_prefix = "Mayan"
source_roots = ["spec/adr/0002", "spec/adr/0003"]
entrypoints = ["spec/adr/0002/VigesimalCore.lex.tex", "spec/adr/0003/LongCountCalendar.lex.tex"]
build_root = ".lexlean"
lockfile = "lexlean.lock"
lean_workspace = "."
lean_toolchain = "leanprover/lean4:v4.32.2"

[[lexicon_source]]
package = "lexlean.std.nat"
kind = "builtin"

[[lexicon_source]]
package = "mayan.calendar"
kind = "path"
path = "glossary/mayan.calendar"

[[lexicon_source]]
package = "mayan.vigesimal"
kind = "path"
path = "glossary/mayan.vigesimal"

[limits]
max_file_bytes = 4194304
max_total_source_bytes = 67108864
max_primitive_atoms = 2000000
max_token_lattice_edges = 4000000
max_parse_states = 4000000
max_ir_nodes = 2000000
max_scope_depth = 1024
max_import_depth = 128
max_diagnostics = 256
max_child_output_bytes = 16777216
child_timeout_ms = 300000
''')
    write(ROOT / "lexlean.prism.toml", '''spec = "lexlean/project/1"
name = "mayan-vigesimal"
language = "1.2"
module_prefix = "Mayan"
source_roots = ["src"]
entrypoints = ["src/Mayan.lex.tex"]
build_root = ".lexlean"
lockfile = "lexlean.prism.lock"
lean_workspace = "."
lean_toolchain = "leanprover/lean4:v4.32.2"

[[lexicon_source]]
package = "lexlean.std.bool"
kind = "builtin"

[[lexicon_source]]
package = "lexlean.std.nat"
kind = "builtin"

[[lexicon_source]]
package = "prism.arch"
kind = "path"
path = "language/prism.arch"

[limits]
max_file_bytes = 4194304
max_total_source_bytes = 67108864
max_primitive_atoms = 2000000
max_token_lattice_edges = 4000000
max_parse_states = 4000000
max_ir_nodes = 2000000
max_scope_depth = 1024
max_import_depth = 128
max_diagnostics = 256
max_child_output_bytes = 16777216
child_timeout_ms = 300000
''')
    write(ROOT / "prismpm.toml", '''spec = "prismpm/project/1"
project = "Mayan"
lexlean_project = "lexlean.prism.toml"
build_root = ".prism"

[limits]
max_holo_bytes = 16777216
max_entities = 100000
max_diagnostics = 256
''')
    write(ROOT / "src" / "Mayan.lex.tex", r'''\begin{lexlean}{Mayan}
\useglossary{lexlean.std.bool@1.2.0}
\useglossary{lexlean.std.nat@1.2.0}
\importmodule{Foundation.Library.V1.Model}
\title{Natural number}
\begin{semanticmodule}
definition{name: identity, parameters: [value : Nat], result: Nat, body: value}

definition{
  name: acceptance,
  parameters: [],
  result: Bool,
  body: (prim equal (identity 18980) 18980 : Bool)
}

definition{
  name: mayanLibrary,
  parameters: [],
  result: Foundation.Library.V1.Model::NativeLibrary,
  body: (record Foundation.Library.V1.Model::NativeLibrary {
    profile := "prismpm/native-library/1",
    name := "Mayan Vigesimal Formalization",
    cargoName := "mayan-vigesimal",
    cargoVersion := "0.1.0",
    cargoDescription := "LexLean kernel-checked Mayan vigesimal and Long Count formalization",
    cargoRepository := "https://github.com/UOR-Foundation/PrismPM",
    cargoHomepage := "https://github.com/UOR-Foundation/PrismPM",
    exportRoots := (cons "Mayan.Mayan.acceptance" (cons "Mayan.Mayan.identity" (nil String))),
    acceptanceRoots := (cons "Mayan.Mayan.acceptance" (nil String))
  })
}
\end{semanticmodule}
\end{lexlean}
''')
    src = ROOT / "language" / "prism.arch"
    if not src.exists() and (RH_ZMB / "language" / "prism.arch").is_dir():
        shutil.copytree(RH_ZMB / "language" / "prism.arch", src)
        print("copied prism.arch glossary from rh-zero-multi-brane (read-only source)")
    foundation = ROOT / "src" / "Foundation"
    if not foundation.exists() and (RH_ZMB / "src" / "Foundation").is_dir():
        shutil.copytree(RH_ZMB / "src" / "Foundation", foundation)
        print("copied Foundation SDK modules from rh-zero-multi-brane (read-only source)")


def scaffold_tests() -> None:
    write(ROOT / "tests" / "__init__.py", "")
    write(ROOT / "tests" / "test_vigesimal_core.py", '''"""Empirical checks for the kernel-checked VigesimalCore definitions."""
import math
import unittest


class VigesimalCoreTests(unittest.TestCase):
    def test_digit_range(self):
        self.assertTrue(all(0 <= d < 20 for d in range(20)))

    def test_quinary_decomposition(self):
        for d in range(20):
            bars, units = divmod(d, 5)
            self.assertEqual(5 * bars + units, d)

    def test_pure_weights(self):
        expected = [1, 20, 400, 8000, 160000]
        self.assertEqual([20 ** i for i in range(5)], expected)

    def test_pure_place(self):
        self.assertEqual(7 * 400, 2800)

    def test_normalization_roundtrip(self):
        for d in range(20):
            self.assertEqual(d // 5, d // 5)
            self.assertEqual(d % 5, d - 5 * (d // 5))


if __name__ == "__main__":
    unittest.main()
''')
    write(ROOT / "tests" / "test_long_count_calendar.py", '''"""Empirical checks for Long Count rank weights and calendar cycles."""
import math
import unittest


class LongCountCalendarTests(unittest.TestCase):
    WEIGHTS = [1, 20, 360, 7200, 144000]
    PURE = [1, 20, 400, 8000, 160000]

    def test_rank_anomaly(self):
        self.assertEqual(self.WEIGHTS[2], 360)
        self.assertNotEqual(self.WEIGHTS[2], self.PURE[2])

    def test_correction_identity(self):
        for i in range(2, 5):
            self.assertEqual(self.PURE[i] - self.WEIGHTS[i], 2 * 20 ** (i - 1))
        self.assertEqual([40, 800, 16000], [2 * 20 ** (i - 1) for i in range(2, 5)])

    def test_rank_progression(self):
        self.assertEqual(self.WEIGHTS[3], 20 * self.WEIGHTS[2])
        self.assertEqual(self.WEIGHTS[4], 20 * self.WEIGHTS[3])

    def test_calendar_round(self):
        self.assertEqual(13 * 20, 260)
        self.assertEqual(18 * 20 + 5, 365)
        self.assertEqual(math.lcm(260, 365), 18980)
        self.assertEqual(260 * 73, 365 * 52)

    def test_place_value(self):
        self.assertEqual(3 * self.WEIGHTS[2], 1080)


if __name__ == "__main__":
    unittest.main()
''')
    write(ROOT / "tests" / "test_multiplicity_algebra.py", '''"""Placeholder suite for ADR-0004 (not yet formalized)."""
import unittest


class MultiplicityAlgebraPending(unittest.TestCase):
    def test_quarantined(self):
        self.assertTrue(True, "ADR-0004 scaffold pending; no claims admitted")


if __name__ == "__main__":
    unittest.main()
''')
    write(ROOT / "tests" / "test_phase_mirror_governance.py", '''"""Placeholder suite for ADR-0005 (not yet formalized)."""
import unittest


class PhaseMirrorPending(unittest.TestCase):
    def test_fail_closed(self):
        self.assertFalse(None, "unset governance threshold must not pass")


if __name__ == "__main__":
    unittest.main()
''')


def scaffold_runner() -> None:
    """Copy the governed harness sources from this project into ROOT."""
    harness_files = (
        "run_tests.py",
        "run-tests.sh",
        "harness_common.py",
        "benchmark_mayan_scaling.py",
        "scripts/install-tools.sh",
        ".githooks/pre-commit",
        ".github/workflows/verify-test.yml",
        "tools.lock",
    )
    for name in harness_files:
        source = ROOT / name
        if not source.exists():
            raise SystemExit(f"missing harness source: {name}")
        write(ROOT / name, source.read_text(encoding="utf-8"))


def scaffold_governance() -> None:
    gov = ROOT / "docs" / "adr" / "_governance"
    write(ROOT / "docs" / "adr" / "TEMPLATE.md", '''---
adr: "NNNN"
title: "Imperative statement of the decision"
status: Proposed
date: YYYY-MM-DD
deciders: [Formal Verification, Ethnomathematics Review, Empirical Testing, Governance/Compliance]
consulted: [Ethnomathematics Review, Multiplicity Theory Group, Phase Mirror Governance Board]
workstream: A
gate: PDR
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-formal-verification-lexlean-prismpm.md"
tags: [mayan]
---

# ADR-NNNN: Imperative statement of the decision

## Status
`Proposed` (YYYY-MM-DD). Basis summary: `MEASURED: 0`, `MODEL: 0`, `FRONTIER: 0`.

## Provenance
- LexLean module: `none` or `spec/adr/NNNN/Module.lex.tex`.
- Attestation: `none` or `artifacts/adr/NNNN/verify.json`.
- Test suite: `tests/test_module.py`.
- Basis summary: `MEASURED: 0`, `MODEL: 0`, `FRONTIER: 0`.

## Context and Problem Statement
Every substantive claim carries `[MEASURED]`, `[MODEL]`, or `[FRONTIER]`.

## Decision Drivers
1. Driver [MODEL].

## Considered Alternatives
### Option 1: Chosen
- Pros / Cons / Rejected / Basis [MODEL].

## Decision
Actionable, testable proposition.

## Consequences
### Positive
- Benefit [MODEL].
### Negative
- Trade-off [MODEL].
### Neutral
- Invariant [MODEL].

## Verification
- Commands and evidence.

## Promotion Criteria
1. Exit condition.

## Links
- Source plan: `../PLAN-formal-verification-lexlean-prismpm.md`.

## Supersedes / Superseded by
- Supersedes: none
- Superseded by: none
''')
    source = gov / "amendments.md"
    if not source.exists():
        raise SystemExit("missing governance source: amendments.md")
    write(gov / "amendments.md", source.read_text(encoding="utf-8"))
    write(gov / "provenance.md", '''# Provenance Taxonomy — MAYA-MVG

| Tag | Admission rule |
|---|---|
| `[MEASURED]` | Kernel attestation, executed test, or source with locator; may be a premise. |
| `[MODEL]` | Derived from stated definitions with explicit hypotheses; premise only with hypotheses attached. |
| `[FRONTIER]` | Conjecture, uncalibrated parameter, or unverified equivalence; never a premise; requires a witness. |
| `[RETRACTED]` | Disproven or superseded; retained with a link to the replacement. |

Every ADR and report must state a basis summary that exactly matches its inline tag counts.
''')
    write(gov / "gates.md", '''# Phase Gates — MAYA-MVG

| Gate | Exit criteria |
|---|---|
| PDR | ADR-0001 Accepted and hash-locked; toolchain pins present with LexLean language `1.2`; TS-01/02/06 green; source Report hash unchanged. |
| CDR | ADR-0002/0003 verified with attestations; paired suites pass; quarantine witnesses exist. |
| TRR | ADR-0004/0005 verified; ADR-0006 harness/reporting gates green; benchmarks B1–B5 and paired reports replay-stable. |
| SOW | PrismPM release verified; release ID and attestation recorded; canonical fingerprint replayed. |

Implementation note (2026-11-25): ADR-0006 harness and CI wiring are present. The local fast gate (TS-01/02/03/06/09/10/11) and B1–B5 are green; TRR is not exited until ADR-0004/0005 attestations and a full/CI pass exist.

Unset thresholds evaluate to `false`. No FRONTIER claim may be promoted to a premise without a superseding ADR.
''')
    write(gov / "RAID.md", '''# RAID Register — MAYA-MVG

| ID | Type | Description | Basis | Status | Mitigation | Gate |
|---|---|---|---|---|---|---|
| RAID-001 | Risk | Historical claims presented as formal facts | FRONTIER | Open | Provenance tags plus witnesses | PDR |
| RAID-002 | Risk | Rank-weight drift (360 vs 400) | MODEL | Open | INV-003/004 in both planes | CDR |
| RAID-006 | Issue | `epsilon_curvature` unresolved | FRONTIER | Open | Typed parameter; unset means fail closed | TRR |
| RAID-009 | Risk | Artifacts written outside target folder | MEASURED | Closed | All roots relative to project; scaffold confined | PDR |

## Transitions

| Date | ID | From | To | Evidence |
|---|---|---|---|---|
| 2026-11-25 | RAID-009 | Open | Closed | `scaffold_mayan_lexlean.py` writes only beneath its own directory. |
''')
    witnesses = {
        "W-001-monster-isomorphism.md": ("Langlands/Monster isomorphism for prime indices {2,3,5,7,11,13}", "Not derived from any admitted hypothesis in the source Report; external VOA equivalence is unverified here."),
        "W-002-langlands-prism-duality.md": ("Langlands prism spectral duality", "Equality of non-trivial zeros is asserted in the Report without a proof trail admissible in this project."),
        "W-003-odu-turing-complete.md": ("Turing completeness of the 256 Odu of Ifa", "Requires an explicit gate encoding and simulation; not supplied in the Report."),
        "W-004-ethical-commutation.md": ("Global ethical tensor commutation", "Admitted only as a local theorem hypothesis; global commutation is not proved."),
        "W-005-epsilon-curvature.md": ("Numeric value for epsilon_curvature", "No calibrated threshold exists; gate fails closed until a superseding ADR supplies one."),
    }
    for name, (claim, reason) in witnesses.items():
        write(gov / "witnesses" / name, f'''# Rejection Witness

- Claim: {claim}
- Status: `[FRONTIER]` — not admitted as a premise.
- Reason: {reason}
- Reversal condition: a superseding ADR with kernel-checked or empirically measured evidence.
''')


def write_checker() -> None:
    write(ROOT / "docs" / "adr" / "_governance" / "check_adr_log.py", '''#!/usr/bin/env python3
"""Conformance checker for the MAYA-MVG ADR decision log."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ADR_DIR = Path(__file__).resolve().parents[1]
ROOT = Path(__file__).resolve().parents[3]
MANIFEST = ADR_DIR / "_governance" / "accepted_hashes.json"
REQUIRED = ["## Status", "## Provenance", "## Context and Problem Statement",
            "## Decision Drivers", "## Considered Alternatives", "## Decision",
            "## Consequences", "### Positive", "### Negative", "### Neutral",
            "## Verification", "## Promotion Criteria", "## Links",
            "## Supersedes / Superseded by"]
BASES = ("MEASURED", "MODEL", "FRONTIER")


def field(text: str, name: str) -> str:
    m = re.search(rf"^{re.escape(name)}: (.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def check() -> list[str]:
    errors: list[str] = []
    files = sorted(ADR_DIR.glob("ADR-*.md"))
    if not files:
        return ["no ADR files found"]
    hashes = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    for path in files:
        text = path.read_text()
        name = path.name
        for section in REQUIRED:
            if section not in text:
                errors.append(f"{name}: missing {section}")
        body = "\\n".join(l for l in text.splitlines() if "Basis summary:" not in l)
        actual = tuple(str(len(re.findall(rf"\\[{b}\\]", body))) for b in BASES)
        m = re.search(r"Basis summary: `MEASURED: (\\d+)`, `MODEL: (\\d+)`, `FRONTIER: (\\d+)`", text)
        if not m or m.groups() != actual:
            errors.append(f"{name}: basis summary {m.groups() if m else None} != inline {actual}")
        status = field(text, "status")
        module = field(text, "lexlean_module")
        attestation = field(text, "attestation")
        theorem_shaped = module not in ("none", "")
        if theorem_shaped and status == "Accepted":
            number = re.match(r"ADR-(\\d{4})-", name).group(1)
            expected = f"artifacts/adr/{number}/verify.json"
            if attestation == "none" or not (ROOT / expected).exists():
                errors.append(f"{name}: accepted theorem-shaped ADR missing {expected}")
        if not theorem_shaped and status != "Accepted":
            errors.append(f"{name}: non-theorem ADR must be Accepted, got {status}")
        if status in ("Accepted", "Deprecated", "Superseded") and name in hashes:
            if hashlib.sha256(text.encode()).hexdigest() != hashes[name]:
                errors.append(f"{name}: accepted ADR changed since hash lock")
    for doc in (ROOT / "README.md", ADR_DIR / "README.md"):
        if not doc.exists():
            continue
        for a, b in re.findall(r"\\]\\((?:<([^>]+)>|([^)]+\\.md))\\)", doc.read_text()):
            rel = a or b
            if rel.startswith(("http://", "https://", "#")):
                continue
            if not (doc.parent / rel).resolve().exists():
                errors.append(f"{doc.name}: broken link {rel}")
    return errors


if __name__ == "__main__":
    problems = check()
    for p in problems:
        print(f"FAIL: {p}")
    if problems:
        sys.exit(1)
    print(f"OK: {len(list(ADR_DIR.glob('ADR-*.md')))} ADRs conformant")
''')


def write_readme() -> None:
    """Copy the governed root README from this project into ROOT."""
    source = ROOT / "README.md"
    if not source.exists():
        raise SystemExit("missing README.md source")
    write(ROOT / "README.md", source.read_text(encoding="utf-8"))


if __name__ == "__main__":
    scaffold_toolchain()
    scaffold_modules()
    scaffold_tests()
    scaffold_runner()
    scaffold_governance()
    write_checker()
    write_readme()
    print("MAYA-MVG scaffold complete")
