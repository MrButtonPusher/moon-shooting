# Plan: Production-Grade Formulation and Formal Verification of MAYA-MVG with LexLean and PrismPM

**Project:** MAYA-MVG — Mayan Vigesimal Mathematics, Multiplicity Theory, and Phase Mirror Governance
**Target folder (single source of production):** `/run/media/multiplic/AGI/prismagi/mount/MOONSHOT/mayan/`
**Source of truth:** [`../Mayan Math Multiplicity Governance Report.md`](<../Mayan Math Multiplicity Governance Report.md>) (hereafter **the Report**), treated as immutable research input.
**Subsequent decision record:** [`adr/ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md`](adr/ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md)
**Harness/reporting decision:** [`adr/ADR-0006-adopt-benchmark-test-harness-ci-reporting.md`](adr/ADR-0006-adopt-benchmark-test-harness-ci-reporting.md) and [`PLAN-benchmark-test-harness-ci-reporting.md`](PLAN-benchmark-test-harness-ci-reporting.md)
**Date:** 2026-11-25
**Status:** Active — PDR governance accepted (ADR-0001, 2026-11-25, project-owner instruction; independent role sign-off not asserted). CDR scaffold in progress. Active LexLean language pin is `1.2` per owner instruction; see `adr/_governance/amendments.md`. Formal verification is pending.

---

## 0. Scope Boundary and Non-Spoliation Contract

1. **Containment:** Every produced file, build root, cache, log, report, attestation, and generated crate lives under the target folder. No artifact, hook, or configuration is written to any sibling project, user home, or system directory. Tool executables are invoked read-only from the installed toolchain.
2. **Source immutability:** The Report is never edited. Corrections, interpretations, and formalizations are new, separately addressable artifacts with explicit links back to the affected Report section.
3. **No silent omission:** Every substantive claim in the Report is either (a) formalized and verified, (b) tested empirically, or (c) explicitly quarantined with a basis tag and a rejection witness. There is no fourth category.
4. **Fail-closed defaults:** Any gate whose threshold is unresolved (notably the Ricci-curvature breaker `epsilon_curvature` in Report §Phase Mirror) evaluates to `false`. Unset parameters never mean "pass".

---

## 1. Executive Summary

The Report joins three domains that are usually kept apart:

1. **Mayan ethnomathematics** — a vigesimal (base-20) positional system with dot/bar/shell glyphs, a deliberate chronological anomaly at the third rank (360 instead of 400), and interlocking 260-day / 365-day calendar cycles.
2. **Multiplicity Theory** — prime-indexed recursive tensor updates, a finite-set normalizer `Λ_m`, ancestral prime sieve filters, and a Conscious Sovereignty Layer (CSL) with hard-stop and commutation laws.
3. **Phase Mirror governance** — a Mirror → Dissonance → Phase diagnostic pipeline that converts friction into auditable, binding controls with explicit owners, metrics, horizons, and safety gates.

The risk in such a synthesis is not arithmetic error but **unfalsifiable prose**: claims that look formal but have no kernel-checked meaning, no executable test, and no stated epistemic status. This plan eliminates that risk by applying the same discipline used in the mature sibling projects (`monster`, `rh-zero-multi-brane`):

$$\text{Report Claim} \longrightarrow \text{ADR} \longrightarrow \text{LexLean } \texttt{.lex.tex} \longrightarrow \text{Lean 4 Kernel Proof} \longrightarrow \text{Empirical Test} \longrightarrow \text{PrismPM Release Artifact}$$

Every link is content-addressed; every decision is append-only; every unverified claim is tagged and visible.

---

## 2. Objectives, Non-Goals, and Success Criteria

### 2.1 Objectives

| ID | Objective | Measurable Outcome |
|---|---|---|
| O-1 | Formalize the finite, decidable core of Mayan arithmetic | LexLean module `VigesimalCore` verifies with zero `sorry`, zero dynamic axioms |
| O-2 | Formalize the pure-vs-chronological divergence | Theorem proving the exact rank-2+ correction, plus calendar periodicity theorems |
| O-3 | Formalize the checkable part of Multiplicity Theory | `Λ_m` positivity, sieve decidability, CSL hard-stop/idempotence laws verified |
| O-4 | Turn Phase Mirror governance into executable predicates | Gate/lever/recursion-bound conformance checker with fail-closed semantics |
| O-5 | Package a reproducible release | `prismpm check` + `prismpm verify` green; content-addressed attestation recorded |
| O-6 | Prove reproducibility | Canonical SHA-256 fingerprint unchanged across two consecutive clean runs |

### 2.2 Non-Goals (explicitly out of scope for MVP)

- Proving the historical accuracy of astronomical values quoted in the Report (365.242 d, 29.5308 d) — these remain `MEASURED` *citations*, not formal theorems.
- Proving the Monster-group isomorphism, Langlands-prism spectral duality, or Turing completeness of the 256 Odu of Ifa — these remain `FRONTIER` and are **not** introduced as axioms.
- Choosing a numeric value for `epsilon_curvature` without an explicit, recorded decision. The parameter is typed and fail-closed now; calibration is a separate ADR.
- Building any stateful runtime, agent, or deployment; PrismPM is used for model verification/packaging only.

### 2.3 Definition of Done

A work item is done only when all of the following hold:

- [ ] Decision recorded in an ADR with a basis tag on every substantive claim.
- [ ] LexLean module formats (`lexlean fmt --check`), locks (`lexlean lock --check`), checks (`lexlean check`), and verifies (`lexlean verify`) with exit 0.
- [ ] Corresponding Python invariant suite passes with exact expected assertion count.
- [ ] Evidence written to `reports/` inside the target folder in both Markdown and JSON.
- [ ] Cross-reference in the traceability matrix updated; no orphan ADR or orphan test.

---

## 3. Epistemic Provenance Policy

Every claim carries exactly one basis tag. Tags are mandatory in ADRs, specifications, and reports.

| Tag | Meaning | Admission Rule |
|---|---|---|
| `[MEASURED]` | Kernel-checked proof attestation, executed test, or cited source with locator | May be used as a premise |
| `[MODEL]` | Derived from stated definitions under explicit hypotheses | May be used as a premise only with hypotheses attached |
| `[FRONTIER]` | Conjecture, uncalibrated parameter, or external/unverified equivalence | Must be quarantined; cannot be a premise; needs a rejection witness |
| `[RETRACTED]` | Disproven or superseded | Retained in place with link to replacement; never deleted |

**Quarantine register (initial):** Langlands prism duality; Monster-module isomorphism for prime indices {2,3,5,7,11,13}; Turing completeness of the 256 Odu; global ethical-tensor invariance without commutation hypothesis; any numeric `epsilon_curvature`. Each receives a witness file under `docs/adr/_governance/witnesses/` stating why it is not admitted and what would change that.

---

## 4. Architecture: Two Verification Planes plus a Release Plane

| Dimension | Formal Plane (LexLean / Lean 4) | Empirical Plane (Python) | Release Plane (PrismPM) |
|---|---|---|---|
| Unit of work | Closed-lexicon `.lex.tex` modules + glossary packages | `tests/test_*.py`, `benchmark_mayan_scaling.py` | Native library model + Holo document |
| Claim checked | Algebraic laws, injectivity, periodicity, gating laws | Finite sweeps, conversion round-trips, cycle periods, threshold behavior | Model conformance, generated Rust, sealed artifact |
| Failure prevented | Conceptual sleight-of-hand, hidden axioms | Floating-point drift, off-by-one in rank weights | Configuration drift, unattested binaries |
| Evidence | `artifacts/adr/<id>/verify.json` (content-addressed) | `reports/latest_report.md`, `reports/latest_results.json` | `.prism/build/<id>`, `prismpm.lock` |
| Gate | TS-04 / TS-05 | TS-08 / TS-09 | TS-07 |

The planes are **not** redundant. The formal plane decides what is true; the empirical plane decides whether the implementation behaves as specified at finite scale; the release plane decides whether the exact verified model is what ships.

---

## 5. Formalization Strategy

### 5.1 LexLean conventions

- Language `1.0`, compiler semantics `blake3:fe8a55ba…`, Lean toolchain `leanprover/lean4:v4.32.2`, LexLean `0.4.4`, PrismPM `0.5.0` — all pinned in `lexlean.toml`, `lexlean.prism.toml`, `prismpm.toml`, and their lockfiles.
- One closed lexicon per domain, declared under `glossary/`:
  `mayan.vigesimal`, `mayan.calendar`, `mayan.multiplicity`, `mayan.governance`.
- Modules live at `spec/adr/<NNNN>/<Name>.lex.tex`; the root entrypoint is `src/Mayan.lex.tex`; Lean host is `MayanHost.lean` with `lakefile.toml`.
- No `axiom`, no `sorry`, no `unsafe`, no `admit`. Any required assumption is a hypothesis in a theorem statement with a basis tag in the adjacent ADR.

### 5.2 Module inventory and load-bearing invariants

| Module | Invariants (IDs) | Statement sketch | Basis |
|---|---|---|---|
| `VigesimalCore` | INV-MAYA-001 | Digit `d ∈ {0..19}` has unique quinary decomposition `d = 5·b + u`, `b ∈ {0..3}`, `u ∈ {0..4}` (dot=1, bar=5, shell=0) | MODEL |
| `VigesimalCore` | INV-MAYA-002 | `V_pure(ds) = Σᵢ dᵢ·20ⁱ`; injective on normalized (no leading shell) digit strings | MODEL |
| `LongCountCalendar` | INV-MAYA-003 | Rank weights `w = [1,20,360,7200,144000]`; `w₂ = 18·w₁`, `wᵢ₊₁ = 20·wᵢ` otherwise; strictly increasing | MODEL |
| `LongCountCalendar` | INV-MAYA-004 | Exact divergence: `V_pure(ds) − V_lc(ds) = Σ_{i≥2} 2·20^{i−1}·dᵢ` (equals `40d₂ + 800d₃ + 16000d₄` at five ranks) | MODEL |
| `LongCountCalendar` | INV-MAYA-005 | `lcm(260,365) = 18980 = 52·365 = 73·260`; Tzolk'in/Haab' pair repeats iff cycle count is a multiple of 18980 | MEASURED |
| `MultiplicityAlgebra` | INV-MAYA-006 | For finite nonempty `P_N ⊂ Prime`, `Λ_m = (Σ_{p∈P_N} 1/p)⁻¹` is a positive rational and `Λ_m ≤ min P_N` | MODEL |
| `MultiplicityAlgebra` | INV-MAYA-007 | APE membership `ψ_C(p) ≡ ω_C(t) mod N_C(t)` is decidable when `N_C(t) > 0`; filtered set is finite | MODEL |
| `MultiplicityAlgebra` | INV-MAYA-008 | CSL gate `σ ∈ {0,1}`: `σ·(σ·x) = σ·x` and `σ = 0 ⇒ x' = 0` (hard stop). Ethical commutation `[M,E]=0` remains a *hypothesis*, never a proved global fact | MODEL / FRONTIER |
| `PhaseMirrorGovernance` | INV-MAYA-009 | Governance record requires basis tag, tension tag ∈ {S,T,E,Ec,P}, and Owner/Lever/Metric/Horizon quartet; conformance is decidable | MODEL |
| `PhaseMirror Governance` | INV-MAYA-010 | Recursion bound: after two artifact-free audit turns, the third turn emits no audit artifact and returns `HALT` | MODEL |
| `PhaseMirror Governance` | INV-MAYA-011 | Release predicate = conjunction of five gates; any gate with unset threshold (e.g. `epsilon_curvature`) fails closed | MODEL / FRONTIER |
| `Mayan` (PrismPM root) | INV-MAYA-012 | Certified native-library model exports `acceptance` root over the verified `MultiplicityAlgebra` and `Governance` roots | MODEL |

### 5.3 Empirical suites (one-to-one with formal modules)

- `tests/test_vigesimal_core.py` — digit decomposition uniqueness, normalization, round-trips.
- `tests/test_long_count_calendar.py` — weight recurrence, exact-correction identity, lcm/period sweeps, round-trip conversion.
- `tests/test_multiplicity_algebra.py` — `Λ_m` positivity/bounds over finite prime sets, sieve membership, CSL idempotence and zero-gate behavior.
- `tests/test_phase_mirror_governance.py` — conformance of all six Report levers, recursion-bound counter, fail-closed unset thresholds.

Benchmarks (`benchmark_mayan_scaling.py`): B1 digit-stream scaling to 10⁴ ranks; B2 Long Count conversion sweep over 10⁶ random vectors; B3 `Λ_m` stability under prime cutoff growth; B4 calendar-cycle period sweep across 10⁴ Tzolk'in/Haab' offsets. Each records latency, throughput, and numerical residual with explicit pass thresholds.

---

## 6. Traceability Matrix

| Report section | ADR | Spec module | Theorem / invariant | Test | Attestation |
|---|---|---|---|---|---|
| "Architectural Foundations of Mayan Vigesimal Mathematics" | ADR-0002 | `spec/adr/0002/VigesimalCore.lex.tex` | INV-001/002 | `test_vigesimal_core.py` | `artifacts/adr/0002/verify.json` |
| "Long Count anomaly / calendar engine" | ADR-0003 | `spec/adr/0003/LongCountCalendar.lex.tex` | INV-003/004/005 | `test_long_count_calendar.py` | `artifacts/adr/0003/verify.json` |
| "Formal Architecture of Multiplicity Theory" | ADR-0004 | `spec/adr/0004/MultiplicityAlgebra.lex.tex` | INV-006/007/008 | `test_multiplicity_algebra.py` | `artifacts/adr/0004/verify.json` |
| "Phase Mirror Methodology and Diagnostic Tension Mapping" | ADR-0005 | `spec/adr/0005/PhaseMirrorGovernance.lex.tex` | INV-009/010/011 | `test_phase_mirror_governance.py` | `artifacts/adr/0005/verify.json` |
| "Strategic Actions" (six levers, five gates) | ADR-0005 | `spec/adr/0005/PhaseMirrorGovernance.lex.tex` | INV-009/010/011 | `test_phase_mirror_governance.py` | `artifacts/adr/0005/verify.json` |
| Release packaging of verified model | ADR-9999 | `src/Mayan.lex.tex` | INV-012 | `run_tests.py` TS-07 | `prismpm.lock` + release ID |
| Entire synthesis (this plan's decision) | **ADR-0001** | none (architecture) | none | `check_adr_log.py` | ADR hash manifest |

ADR numbering is append-only and never reused. A change to an `Accepted` ADR requires a new numbered ADR declaring `supersedes`.

---

## 7. Governance Discipline

### 7.1 Status model

`Proposed → Accepted → Deprecated | Superseded`. Once `Accepted`, the ADR text is hashed (SHA-256) into `docs/adr/_governance/accepted_hashes.json` and is immutable. `docs/adr/_governance/check_adr_log.py` validates sequential numbering, mandatory sections, basis-tag concordance, and hash integrity on every run.

### 7.2 Mandatory ADR sections (14, per sibling-project template)

Frontmatter (`adr`, `title`, `status`, `date`, `deciders`, `consulted`, `workstream`, `gate`, `lexlean_module`, `attestation`, `supersedes`, `superseded_by`, `source_plan`, `tags`) plus: Status, Provenance, Context and Problem Statement, Decision Drivers, Considered Alternatives, Decision, Consequences (Positive/Negative/Neutral), Verification, Promotion Criteria, Links, Supersedes/Superseded by.

### 7.3 Advisory boards (decision roles, not a claim of actual convening)

Formal Verification, Ethnomathematics Review, Empirical Testing, Governance/Compliance. This ADR is `Proposed` until those roles record acceptance; nothing in this plan asserts they have been consulted.

---

## 8. Toolchain and Reproducibility

| Suite | Command | Pass criterion |
|---|---|---|
| TS-01 | `lexlean --version`, `prismpm --version`, `lean --version`, `python3 --version` | LexLean 0.4.4, semantics `blake3:fe8a55ba…`, PrismPM 0.5.0, Lean v4.32.2, Python ≥ 3.10 |
| TS-02 | `lexlean fmt --check`, `lexlean lock --check` | Exit 0; both lockfiles current |
| TS-03 | `lake build` | Exit 0; `MayanHost` compiles cleanly |
| TS-04 | `lexlean check --all` | Exit 0; all declared entrypoints produce valid IR |
| TS-05 | `lexlean verify --all` | Exit 0; zero `sorry`, zero dynamic axioms; attestation emitted |
| TS-06 | `python3 docs/adr/_governance/check_adr_log.py` | Exit 0; all ADRs conformant; hashes verified |
| TS-07 | `prismpm check`, `prismpm build`, `prismpm verify` | Exit 0; model verified through Lean/leanchecker/LCNF/generated Rust |
| TS-08 | `python3 run_tests.py` | All declared assertions pass (exact counts recorded in report) |
| TS-09 | `python3 benchmark_mayan_scaling.py` | B1–B4 within thresholds |
| TS-10 | paired report generation | MD + JSON emitted; canonical fingerprint stable on rerun |

**Canonical fingerprint:** strip `timestamp`, `duration_ms`, paths, and volatile counters; canonicalize JSON with sorted keys and UTF-8; `SHA-256` the bytes. Idempotent reruns must produce an identical fingerprint, preventing false documentation drift.

**CI/CD (local-first):** `.githooks/pre-commit` runs `./run-tests.sh --hook` and fails closed; `scripts/install-tools.sh --verify tools.lock` checks tool digests; an optional GitHub Actions workflow mirrors TS-01…TS-10 but is not required for local acceptance. No CI step writes outside the target folder.

---

## 9. Workstreams and Phase Gates

### Workstream A — Governance and Architecture (PDR)
- ADR-0001 (this record's subject): adopt LexLean + PrismPM dual-plane architecture, provenance policy, fail-closed gates.
- Deliverables: `docs/adr/` skeleton, template, index, hash manifest, conformance checker, toolchain pins.

**PDR exit:** ADR-0001 `Accepted`; TS-01/02/06 green; source Report unchanged (hash recorded).

### Workstream B — Arithmetic and Calendar Core (CDR)
- ADR-0002: `VigesimalCore`. ADR-0003: `LongCountCalendar` incl. anomaly correction and calendar round.
- Deliverables: two LexLean modules, Lean kernel attestations, two Python suites.

**CDR exit:** TS-03/04/05/08 green for modules 0002/0003; all INV-001…005 verified; quarantine register populated.

### Workstream C — Multiplicity and Governance Formalization (TRR)
- ADR-0004: `MultiplicityAlgebra`. ADR-0005: `PhaseMirrorGovernance`. ADR-0006: harness, benchmarks, and CI.
- Deliverables: two further modules, full harness, B1–B4 benchmarks, paired reports, pre-commit gate.

**TRR exit:** TS-08/09/10 green; `epsilon_curvature` remains unset and gates fail closed; no FRONTIER claim used as premise.

### Workstream D — Release and Evidence (SOW)
- ADR-9999: PrismPM foundry surface, native-library model, sealed evidence bundle.
- Deliverables: `prismpm.lock`, `.prism/build/<id>`, release report, final traceability matrix.

**SOW exit:** TS-07 green; release ID and attestation recorded inside `reports/`; fingerprint replayed.

---

## 10. Proposed Directory Layout (all inside target folder)

```text
/run/media/multiplic/AGI/prismagi/mount/MOONSHOT/mayan/
├── Mayan Math Multiplicity Governance Report.md   # immutable input
├── README.md                                       # dashboard & entrypoint
├── lexlean.toml / lexlean.lock
├── lexlean.prism.toml / lexlean.prism.lock
├── prismpm.toml / prismpm.lock
├── lean-toolchain / lakefile.toml / lake-manifest.json
├── MayanHost.lean
├── src/Mayan.lex.tex                               # PrismPM root model
├── glossary/                                       # four closed lexicons
├── spec/adr/0002/VigesimalCore.lex.tex
├── spec/adr/0003/LongCountCalendar.lex.tex
├── spec/adr/0004/MultiplicityAlgebra.lex.tex
├── spec/adr/0005/PhaseMirrorGovernance.lex.tex
├── artifacts/adr/<NNNN>/verify.json                 # kernel attestations
├── tests/                                          # four invariant suites
├── run_tests.py / run-tests.sh / benchmark_mayan_scaling.py
├── reports/                                        # MD + JSON + logs
├── docs/
│   ├── PLAN-formal-verification-lexlean-prismpm.md # this plan
│   └── adr/
│       ├── README.md                               # decision-log index
│       ├── TEMPLATE.md
│       ├── ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md
│       └── _governance/
│           ├── provenance.md / gates.md / RAID.md
│           ├── accepted_hashes.json
│           ├── witnesses/
│           └── check_adr_log.py
└── .githooks/pre-commit / scripts/install-tools.sh / tools.lock
```

---

## 11. RAID Register (Initial Seeding)

| ID | Type | Description | Basis | Mitigation / Owner | Gate |
|---|---|---|---|---|---|
| RAID-001 | Risk | Historical/numerical claims in the Report presented as formal facts | FRONTIER | Provenance tags + quarantine witnesses; Formal Verification | PDR |
| RAID-002 | Risk | Rank-weight drift: 360 vs 400 misencoded in conversion routines | MODEL | INV-003/004 in both planes; Ethnomathematics Review | CDR |
| RAID-003 | Risk | Universe over extended cycle counts overflows naive integers | MEASURED | Use arbitrary-precision Nat/Int; Empirical Testing | CDR |
| RAID-004 | Risk | `Λ_m` undefined for empty or non-finite prime index set | MODEL | Nonempty/finite hypotheses mandatory; Formal Verification | TRR |
| RAID-005 | Assumption | Multiplicity and Mayan calendar share a multiplicity structure | FRONTIER | Keep as tagged synthesis, not a premise; Governance | TRR |
| RAID-006 | Issue | `epsilon_curvature` unresolved in Report | FRONTIER | Typed parameter; unset ⇒ gate false; Governance | TRR |
| RAID-007 | Assumption | Ethical tensor commutation `[M,E]=0` is globally available | FRONTIER | Record as hypothesis; do not prove globally; Formal Verification | TRR |
| RAID-008 | Dependency | Pinned LexLean/PrismPM/Lean toolchains must remain available | MEASURED | `tools.lock` + digest verification; Empirical Testing | PDR |
| RAID-009 | Risk | Generated artifacts leak outside target folder (build roots, caches) | MEASURED | All roots configured relative to project; pre-commit path audit | SOW |

---

## 12. Next Actions

1. Record acceptance of ADR-0001 by the advisory roles; hash it into `accepted_hashes.json`.
2. Create the governance skeleton and toolchain pin files under the target folder.
3. Author ADR-0002 and ADR-0003 with `VigesimalCore` / `LongCountCalendar` specifications and paired Python suites; close CDR.
4. Proceed through Workstreams C and D; never promote a `FRONTIER` claim into a premise.
