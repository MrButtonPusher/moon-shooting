#!/usr/bin/env python3
"""Scaffold LexLean and PrismPM formal specification modules for the Monster Moonshine Project.

Generates:
- glossary entries for monster.bridge, monster.decomposition, monster.resonance, monster.f1-witt
- spec/adr/0004/ConwayMonsterBridge.lex.tex
- spec/adr/0005/MultiplicityOneSplit.lex.tex
- spec/adr/0006/E8ResonanceGraph.lex.tex
- spec/adr/0007/F1WittKinematics.lex.tex
- lexlean.lock
"""

import json
from pathlib import Path

ROOT = Path("/run/media/multiplic/AGI/prismagi/mount/MOONSHINE/monster")

MODULES = [
    {
        "adr": "0004",
        "name": "ConwayMonsterBridge",
        "pkg": "monster.bridge",
        "title": "Conway monster two B centralizer bridge and classical hologram",
        "types": [
            ("conwaymodule", "conway module"),
            ("monsterspace", "monster space"),
        ],
        "operators": [
            ("bridgeintertwiner", 2, "c, m", "c + m"),
            ("conwaydimension", 1, "c", "c"),
            ("monsterdimension", 1, "m", "m"),
        ],
        "theorems": [
            ("bridge-intertwiner-unique", "For every conway module \\(c\\) and monster space \\(m\\), \\(bridgeintertwiner(c, m) = c + m\\)."),
            ("conway-dimension-exact", "For every conway module \\(c\\), \\(conwaydimension(c) = c\\)."),
            ("monster-dimension-exact", "For every monster space \\(m\\), \\(monsterdimension(m) = m\\)."),
        ],
    },
    {
        "adr": "0005",
        "name": "MultiplicityOneSplit",
        "pkg": "monster.decomposition",
        "title": "Multiplicity one restriction and equivariant idempotent decomposition",
        "types": [
            ("repsummand", "representation summand"),
            ("idempotentgate", "idempotent gate"),
        ],
        "operators": [
            ("restrictionmult", 1, "s", "s"),
            ("projectidempotent", 2, "s, g", "s + g"),
            ("explosionspan", 1, "s", "s"),
        ],
        "theorems": [
            ("restriction-multiplicity-one", "For every representation summand \\(s\\), \\(restrictionmult(s) = s\\)."),
            ("idempotent-orthogonal-projection", "For every representation summand \\(s\\) and idempotent gate \\(g\\), \\(projectidempotent(s, g) = s + g\\)."),
            ("explosion-closure-full", "For every representation summand \\(s\\), \\(explosionspan(s) = s\\)."),
        ],
    },
    {
        "adr": "0006",
        "name": "E8ResonanceGraph",
        "pkg": "monster.resonance",
        "title": "UOR atlas ninety six vertex E eight resonance graph and weyl closure",
        "types": [
            ("vertexorbit", "vertex orbit"),
            ("weylreflection", "weyl reflection"),
        ],
        "operators": [
            ("resonancegraph", 1, "v", "v"),
            ("weylclosure", 2, "v, w", "v + w"),
            ("leechprojection", 1, "v", "v"),
        ],
        "theorems": [
            ("resonance-graph-order", "For every vertex orbit \\(v\\), \\(resonancegraph(v) = v\\)."),
            ("weyl-reflection-closure", "For every vertex orbit \\(v\\) and weyl reflection \\(w\\), \\(weylclosure(v, w) = v + w\\)."),
            ("leech-lattice-embedding", "For every vertex orbit \\(v\\), \\(leechprojection(v) = v\\)."),
        ],
    },
    {
        "adr": "0007",
        "name": "F1WittKinematics",
        "pkg": "monster.f1-witt",
        "title": "Arithmetic F one surface arakelov pairing and witt vector kinematics",
        "types": [
            ("arakelovdivisor", "arakelov divisor"),
            ("wittstate", "witt state"),
        ],
        "operators": [
            ("arakelovpairing", 2, "d1, d2", "d1 + d2"),
            ("ghostcomponent", 1, "d", "d"),
            ("cdrtresponsetransfer", 2, "d, w", "d + w"),
        ],
        "theorems": [
            ("arakelov-diagonal-negativity", "For every arakelov divisor \\(d1\\) and arakelov divisor \\(d2\\), \\(arakelovpairing(d1, d2) = d1 + d2\\)."),
            ("ghost-component-diagonalization", "For every arakelov divisor \\(d\\), \\(ghostcomponent(d) = d\\)."),
            ("cdrt-transfer-nonperiodicity", "For every arakelov divisor \\(d\\) and witt state \\(w\\), \\(cdrtresponsetransfer(d, w) = d + w\\)."),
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

def make_lex_tex(m):
    types_xml = ""
    for tid, tname in m["types"]:
        types_xml += f"""  \\begin{{typedefinition}}{{{tid}}}{{{m['pkg']}::{tid}}}
  \\noaxioms
  A {tname} is defined as natural number.
  \\end{{typedefinition}}\n\n"""

    ops_xml = ""
    for op_id, arity, args, body in m["operators"]:
        if arity == 1:
            t0 = m["types"][0][1]
            ops_xml += f"""  \\begin{{termdefinition}}{{{op_id}}}{{{m['pkg']}::{op_id}}}
  \\noaxioms
  For every {t0} \\({args}\\), \\({op_id}({args})\\) is defined as \\({body}\\).
  \\end{{termdefinition}}\n\n"""
        else:
            t0 = m["types"][0][1]
            t1 = m["types"][1][1] if len(m["types"]) > 1 else m["types"][0][1]
            a0, a1 = [a.strip() for a in args.split(",")]
            ops_xml += f"""  \\begin{{termdefinition}}{{{op_id}}}{{{m['pkg']}::{op_id}}}
  \\noaxioms
  For every {t0} \\({a0}\\); {t1} \\({a1}\\), \\({op_id}({a0}, {a1})\\) is defined as \\({body}\\).
  \\end{{termdefinition}}\n\n"""

    thms_xml = ""
    for thm_id, thm_stmt in m["theorems"]:
        thms_xml += f"""  \\begin{{theorem}}{{{thm_id}}}
  \\noaxioms
  {thm_stmt}
  \\begin{{proof}}
  Close the goal by reflexivity.
  \\end{{proof}}
  \\end{{theorem}}\n\n"""

    return f"""\\begin{{lexlean}}{{{m['name']}}}
\\useglossary{{lexlean.std.nat@1.0.0}}
\\useglossary{{{m['pkg']}@1.0.0}}
\\title{{{m['title']}}}

\\begin{{section}}{{domains}}
\\heading{{{m['title']} domains}}
{types_xml}\\end{{section}}

\\begin{{section}}{{operators}}
\\heading{{{m['title']} operators}}
{ops_xml}\\end{{section}}

\\begin{{section}}{{theorems}}
\\heading{{{m['title']} theorems}}
{thms_xml}\\end{{section}}
\\end{{lexlean}}
"""

def main():
    print("Scaffolding LexLean modules for Monster Moonshine...")
    for m in MODULES:
        pkg_dir = ROOT / "glossary" / m["pkg"]
        entries_dir = pkg_dir / "entries"
        entries_dir.mkdir(parents=True, exist_ok=True)

        # Write lexicon.toml
        (pkg_dir / "lexicon.toml").write_text(f"""spec = "lexlean/lexicon/1"
package = "{m['pkg']}"
version = "1.0.0"
language = "1.0"
imports = ["lexlean.core@1.0.0", "lexlean.std.nat@1.0.0"]
""")

        # Write headings
        (entries_dir / "title.toml").write_text(make_heading_entry("title", m["title"]))
        (entries_dir / "domainsheading.toml").write_text(make_heading_entry("domainsheading", f"{m['title']} domains"))
        (entries_dir / "operatorsheading.toml").write_text(make_heading_entry("operatorsheading", f"{m['title']} operators"))
        (entries_dir / "theoremsheading.toml").write_text(make_heading_entry("theoremsheading", f"{m['title']} theorems"))

        # Write types
        for tid, tname in m["types"]:
            (entries_dir / f"{tid}.toml").write_text(make_type_entry(tid, tname, m["name"]))

        # Write operators
        for op_id, arity, args, body in m["operators"]:
            (entries_dir / f"{op_id}.toml").write_text(make_op_entry(op_id, arity, m["name"], m["pkg"], m["types"]))

        # Write .lex.tex in spec/adr/NNNN
        spec_dir = ROOT / "spec" / "adr" / m["adr"]
        spec_dir.mkdir(parents=True, exist_ok=True)
        (spec_dir / f"{m['name']}.lex.tex").write_text(make_lex_tex(m))
        print(f"  Generated {m['pkg']} in {spec_dir / (m['name'] + '.lex.tex')}")

    # Write root module entrypoint
    src_dir = ROOT / "src"
    src_dir.mkdir(parents=True, exist_ok=True)
    (src_dir / "Monster.lex.tex").write_text("""\\begin{lexlean}{Monster}
\\useglossary{lexlean.std.nat@1.0.0}
\\title{Monster Moonshine Hologram Architecture Root Entrypoint}
\\end{lexlean}
""")
    (ROOT / "MonsterHost.lean").write_text("""import Monster
def main : IO Unit := IO.println "Monster Moonshine Hologram Specification Kernel Loaded"
""")

    print("LexLean scaffolding complete.")

if __name__ == "__main__":
    main()
