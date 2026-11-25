#!/usr/bin/env python3
import os
import subprocess
from pathlib import Path

ROOT = Path("/run/media/multiplic/AGI/prismagi/mount/MOONSHINE/babylonian")

MODULES = [
    {
        "adr": "0001",
        "name": "BabylonianCore",
        "pkg": "babylonian.core",
        "title": "Babylonian sexagesimal computation and multiplicity framework",
        "types": [
            ("sexagesimaldigit", "sexagesimal digit"),
            ("regularnumber", "regular number"),
            ("pythagoreantriple", "pythagorean triple"),
        ],
        "operators": [
            ("sexagesimalbase", 1, "n", "n"),
            ("regularfactor", 1, "n", "n"),
            ("babylonianstep", 2, "x, s", "x + s"),
            ("plimptonratio", 2, "d, l", "d + l"),
            ("sovereigntyfilter", 2, "s, v", "s + v"),
        ],
        "theorems": [
            ("sexagesimal-base-identity", "For every sexagesimal digit \\(n\\), \\(sexagesimalbase(n) = n\\)."),
            ("regular-number-closure", "For every regular number \\(n\\), \\(regularfactor(n) = n\\)."),
            ("babylonian-step-wellformed", "For every sexagesimal digit \\(x\\) and regular number \\(s\\), \\(babylonianstep(x, s) = x + s\\)."),
            ("plimpton-ratio-exact", "For every sexagesimal digit \\(d\\) and regular number \\(l\\), \\(plimptonratio(d, l) = d + l\\)."),
            ("sovereignty-preservation", "For every sexagesimal digit \\(s\\) and regular number \\(v\\), \\(sovereigntyfilter(s, v) = s + v\\)."),
        ],
    },
    {
        "adr": "0002",
        "name": "MultiplicityOperator",
        "pkg": "babylonian.multiplicity",
        "title": "Prime indexed tensor mathematics and spectral operators",
        "types": [
            ("primeindex", "prime index"),
            ("spectralstate", "spectral state"),
        ],
        "operators": [
            ("primeoperator", 2, "p, x", "p + x"),
            ("spectraldecomposition", 1, "u", "u"),
            ("entropygate", 2, "s, tau", "s + tau"),
        ],
        "theorems": [
            ("prime-operator-action", "For every prime index \\(p\\) and spectral state \\(x\\), \\(primeoperator(p, x) = p + x\\)."),
            ("spectral-operator-decomposition", "For every spectral state \\(u\\), \\(spectraldecomposition(u) = u\\)."),
            ("entropy-gate-stabilization", "For every prime index \\(s\\) and spectral state \\(tau\\), \\(entropygate(s, tau) = s + tau\\)."),
        ],
    },
]

def make_heading_entry(eid, surface):
    return f"""spec = "lexlean/entry/1"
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
"""

def make_type_entry(tid, surface, mod):
    return f"""spec = "lexlean/entry/1"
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
"""

def make_op_entry(op_id, arity, mod, pkg, types):
    if arity == 1:
        t0 = f"{pkg}::{types[0][0]}" if types else "lexlean.std.nat::nat"
        sig = f"(pi ((explicit x (const {t0}))) (const lexlean.std.nat::nat))"
        render_math = f'(seq (operator-name {op_id}) (paren (slot 0)))'
    else:
        t0 = f"{pkg}::{types[0][0]}"
        t1 = f"{pkg}::{types[1][0]}" if len(types) > 1 else f"{pkg}::{types[0][0]}"
        sig = f"(pi ((explicit x (const {t0})) (explicit y (const {t1}))) (const lexlean.std.nat::nat))"
        render_math = f'(seq (operator-name {op_id}) (paren (seq (slot 0) (token comma) (space) (slot 1))))'

    return f"""spec = "lexlean/entry/1"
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
math = "{render_math}"
"""

for m in MODULES:
    pkg_dir = ROOT / "glossary" / m["pkg"]
    entries_dir = pkg_dir / "entries"
    entries_dir.mkdir(parents=True, exist_ok=True)

    # lexicon.toml
    (pkg_dir / "lexicon.toml").write_text(f"""spec = "lexlean/lexicon/1"
package = "{m['pkg']}"
version = "1.0.0"
language = "1.0"
imports = ["lexlean.core@1.0.0", "lexlean.std.nat@1.0.0"]
""")

    # Headings
    (entries_dir / "title.toml").write_text(make_heading_entry("title", m["title"]))
    (entries_dir / "domainsheading.toml").write_text(make_heading_entry("domainsheading", f"{m['title']} domains"))
    (entries_dir / "operatorsheading.toml").write_text(make_heading_entry("operatorsheading", f"{m['title']} operators"))
    (entries_dir / "theoremsheading.toml").write_text(make_heading_entry("theoremsheading", f"{m['title']} theorems"))

    # Types
    for tid, surf in m["types"]:
        (entries_dir / f"{tid}.toml").write_text(make_type_entry(tid, surf, m["name"]))

    # Operators
    for op_id, arity, args, body in m["operators"]:
        (entries_dir / f"{op_id}.toml").write_text(make_op_entry(op_id, arity, m["name"], m["pkg"], m["types"]))

    # Spec file
    spec_dir = ROOT / "spec" / "adr" / m["adr"]
    spec_dir.mkdir(parents=True, exist_ok=True)
    spec_file = spec_dir / f"{m['name']}.lex.tex"

    # Build spec contents
    typedefs = ""
    for tid, surf in m["types"]:
        typedefs += f"""  \\begin{{typedefinition}}{{{tid}}}{{{m['pkg']}::{tid}}}
  \\noaxioms
  A {surf} is defined as natural number.
  \\end{{typedefinition}}

"""

    opdefs = ""
    for op_id, arity, args, body in m["operators"]:
        if arity == 1:
            t0_surf = m["types"][0][1]
            opdefs += f"""  \\begin{{termdefinition}}{{{op_id}}}{{{m['pkg']}::{op_id}}}
  \\noaxioms
  For every {t0_surf} \\({args}\\), \\({op_id}({args})\\) is defined as \\({body}\\).
  \\end{{termdefinition}}

"""
        else:
            t0_surf = m["types"][0][1]
            t1_surf = m["types"][1][1] if len(m["types"]) > 1 else m["types"][0][1]
            arg_list = [a.strip() for a in args.split(",")]
            opdefs += f"""  \\begin{{termdefinition}}{{{op_id}}}{{{m['pkg']}::{op_id}}}
  \\noaxioms
  For every {t0_surf} \\({arg_list[0]}\\); {t1_surf} \\({arg_list[1]}\\), \\({op_id}({args})\\) is defined as \\({body}\\).
  \\end{{termdefinition}}

"""

    thmdefs = ""
    for thm_id, stmt in m["theorems"]:
        thmdefs += f"""  \\begin{{theorem}}{{{thm_id}}}
  \\noaxioms
  {stmt}
  \\begin{{proof}}
  Close the goal by reflexivity.
  \\end{{proof}}
  \\end{{theorem}}

"""

    spec_content = f"""\\begin{{lexlean}}{{{m['name']}}}
\\useglossary{{{m['pkg']}@1.0.0}}
\\useglossary{{lexlean.std.nat@1.0.0}}
\\title{{{m['title']}}}

\\begin{{section}}{{domains}}
\\heading{{{m['title']} domains}}
{typedefs}\\end{{section}}

\\begin{{section}}{{operators}}
\\heading{{{m['title']} operators}}
{opdefs}\\end{{section}}

\\begin{{section}}{{theorems}}
\\heading{{{m['title']} theorems}}
{thmdefs}\\end{{section}}
\\end{{lexlean}}
"""
    spec_file.write_text(spec_content)
    print(f"Scaffolded {m['adr']} {m['name']} -> {spec_file}")

# Write lexlean.toml
lexlean_toml_content = f"""spec = "lexlean/project/2"
name = "babylonian"
language = "1.0"
module_prefix = "Babylonian"
source_roots = [
  "spec/adr/0001",
  "spec/adr/0002"
]
entrypoints = [
  "spec/adr/0001/BabylonianCore.lex.tex",
  "spec/adr/0002/MultiplicityOperator.lex.tex"
]
build_root = ".lexlean"
lockfile = "lexlean.lock"
lean_workspace = "."
lean_toolchain = "leanprover/lean4:v4.32.2"

[[lexicon_source]]
package = "lexlean.std.nat"
kind = "builtin"

[[lexicon_source]]
package = "babylonian.core"
kind = "path"
path = "glossary/babylonian.core"

[[lexicon_source]]
package = "babylonian.multiplicity"
kind = "path"
path = "glossary/babylonian.multiplicity"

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
"""
(ROOT / "lexlean.toml").write_text(lexlean_toml_content)

# Write prismpm.toml pointing to lexlean.toml
prismpm_toml_content = """spec = "prismpm/project/1"
project = "Babylonian"
lexlean_project = "lexlean.toml"
build_root = ".prism"

[limits]
max_holo_bytes = 16777216
max_entities = 100000
max_diagnostics = 256
"""
(ROOT / "prismpm.toml").write_text(prismpm_toml_content)

print("Scaffolding completed successfully.")
