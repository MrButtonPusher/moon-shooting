# AGENTS.md — Operational Governance & Engineering Directives for Monster Moonshine (MM-CONWAY)

All autonomous agents, tools, automated pipelines, and human developers contributing to the **Monster Moonshine & Conway Hologram Architecture (MM-CONWAY)** subsystem must strictly adhere to the operational guidelines, verification gates, and evidentiary non-spoliation standards codified in this document.

All development, decision registers, verification specifications, and empirical test harnesses are contained strictly within this directory:
`/run/media/multiplic/AGI/prismagi/mount/MOONSHINE/monster/`.

---

## 1. Multi-Agent Governance Model & Epistemic Tiers

Every operation within the MM-CONWAY repository is governed by a three-tier epistemic hierarchy designed to prevent mathematical drift and ensure full reproducibility:

| Tier | Governance Standard | Verification Mechanism | Validation Tool |
|---|---|---|---|
| **Tier 1** | **LexLean Kernel Checking** | Formal specifications authored in `.lex.tex` must be compiled, elaboration-checked, and attested by the official Lean 4 kernel (`v4.32.2`). | `lexlean check`, `lexlean verify` |
| **Tier 2** | **PIRTM (Conservation & Duality)** | Conservation Law: $\forall t \;\exists \bar{t} : t \equiv \pi(t) \oplus \bar{t}$ with $\langle\pi(t), \bar{t}\rangle = 0$. Zero silent omission. Every informal conjecture or non-formalized claim must carry an explicit, content-addressed rejection witness certificate $\bar{t}$. | `artifacts/adr/NNNN/verify.json` |
| **Tier 3** | **Sedona Spine (Non-Spoliation)** | Proof of Non-Spoliation under Sedona Conference Principles 1 & 6. Cryptographically locked ADR hashes in `docs/adr/_governance/accepted_hashes.json`. Verification of basis taxonomy tags (`MEASURED`, `MODEL`, `FRONTIER`) with 0 unmapped leakage. | `python3 docs/adr/_governance/check_adr_log.py` |

---

## 2. Standard Mechanical Execution Checklist for LexLean Formalization

Any agent, tool, or automated pipeline performing a formalization or re-expression alongside this corpus must follow this standard 11-step pipeline without deviation:

- [ ] **1. Create LexLean project configuration** (`lexlean.toml` pointing to target modules and alphabetical `lexicon_source`).
- [ ] **2. Pin toolchain and lake dependencies** (`lean-toolchain` pinned to `v4.32.2`, `lakefile.toml`).
- [ ] **3. Write Lexicon manifests** (`glossary/<pkg>/lexicon.toml` with `spec = "lexlean/lexicon/1"`).
- [ ] **4. Define renderer-safe heading entries** (write numerals as English words to guarantee text channel safety: e.g., "two B", "E eight").
- [ ] **5. Define closed primitive types** (`type-noun` entries in `entries/<type>.toml`).
- [ ] **6. Define operators and render rules** (`function` entries in `entries/<op>.toml` with math slot rendering).
- [ ] **7. Write formal specification module** (`spec/adr/NNNN/<Name>.lex.tex` with domain, operator, and theorem sections).
- [ ] **8. Run lexlean lock and check** (`lexlean lock && lexlean check` to establish linked IR).
- [ ] **9. Run lexlean verify to attest Lean 4 kernel elaboration** (`lexlean verify` generating content-addressed attestation).
- [ ] **10. Store verified kernel attestation** (`artifacts/adr/NNNN/verify.json`).
- [ ] **11. Lock cryptographic ADR hash** (`python3 docs/adr/_governance/check_adr_log.py`).

---

## 3. Dual-Plane System Architecture

The MM-CONWAY repository operates strictly under the **Dual-Plane Architecture** codified in [ADR-0002](docs/adr/ADR-0002-dual-plane-architecture.md):

1. **The Formal Specification Plane (`spec/adr/`)**:
   - Written in LexLean and checked against the official Lean 4 kernel (`v4.32.2`).
   - Hosts `Monster.ConwayMonsterBridge` (2B intertwiner), `Monster.MultiplicityOneSplit` (restriction $196,883 \downarrow_C$), `Monster.E8ResonanceGraph` ($E_8$ resonance skeleton), and `Monster.F1WittKinematics` (signed Arakelov pairing & Rule 30).
   - Certified attestation: `blake3:20098fa2a9674f042846a3524afdaf3035d6716a5df18272f47dede2016689e4`.

2. **The Empirical Test & Benchmark Plane (`run_tests.py`, `benchmark_monster_scaling.py`)**:
   - Implemented in Python 3.10+ and compiled native crates via PrismPM.
   - Executes 16 mathematical unit test assertions and 4 stress benchmark suites (`BENCH-01` through `BENCH-04`).
   - Automatically generates paired reports:
     - Human-readable: `reports/latest_report.md` & `reports/latest_benchmark_report.md`.
     - Machine-readable JSON: `reports/latest_results.json` & `reports/latest_benchmark_results.json`.

---

## 4. Verification & Validation Commands

All verification commands must be executed strictly from `/run/media/multiplic/AGI/prismagi/mount/MOONSHINE/monster/`:

```bash
# 1. Execute the entire 5-plane production test suite:
./run-tests.sh

# 2. Validate Architecture Decision Records (ADRs) governance and hash manifest:
python3 docs/adr/_governance/check_adr_log.py

# 3. Check and verify LexLean formal specification modules:
lexlean lock && lexlean check && lexlean verify

# 4. Execute the 16-assertion empirical test harness:
python3 run_tests.py

# 5. Execute the 4-stage numerical stress benchmark suite:
python3 benchmark_monster_scaling.py

# 6. Validate PrismPM project configuration:
prismpm check
```
