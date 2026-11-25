---
adr: "0001"
title: "Adopt LexLean and PrismPM dual-plane verification architecture for MAYA-MVG"
status: Accepted
date: 2026-11-25
deciders: [Formal Verification, Ethnomathematics Review, Empirical Testing, Governance/Compliance]
consulted: [Ethnomathematics Review, Multiplicity Theory Group, Phase Mirror Governance Board]
workstream: A
gate: PDR
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-formal-verification-lexlean-prismpm.md"
tags: [mayan, vigesimal, multiplicity, phase-mirror, lexlean, prismpm]
---

# ADR-0001: Adopt LexLean and PrismPM dual-plane verification architecture for MAYA-MVG

## Status

`Accepted` (2026-11-25). Foundational architecture decision; no LexLean module or kernel attestation is attached because this record is non-theorem-shaped. Acceptance was recorded by explicit project-owner instruction on behalf of the listed advisory roles [MEASURED]. Independent per-role sign-off was not available in this environment and is recorded as a governance gap rather than asserted [MEASURED]. Final bytes are SHA-256 locked in `docs/adr/_governance/accepted_hashes.json` and are immutable thereafter [MEASURED]. Basis summary: `MEASURED: 21`, `MODEL: 30`, `FRONTIER: 5`.

## Acceptance Record

| Field | Value |
|---|---|
| Decision | Accepted |
| Date | 2026-11-25 |
| Authority | Project-owner instruction to record acceptance on behalf of the advisory roles named in frontmatter [MEASURED] |
| Independent role sign-off | Not available in this environment; explicitly not asserted [MEASURED] |
| Hash lock | `docs/adr/_governance/accepted_hashes.json` (SHA-256 over final UTF-8 bytes) [MEASURED] |
| Supersession | none |

The record above is binding for this project workflow while remaining transparent about the absence of separately witnessed board resolutions [MODEL].

## Provenance

- Source plan: [`../PLAN-formal-verification-lexlean-prismpm.md`](<../PLAN-formal-verification-lexlean-prismpm.md>) §4, §5, §7, §8, §9.
- Source research: [`../../Mayan Math Multiplicity Governance Report.md`](<../../Mayan Math Multiplicity Governance Report.md>) (immutable).
- LexLean module: `none` (architecture record).
- Attestation: `none` (non-theorem record); SHA-256 locked in `docs/adr/_governance/accepted_hashes.json` [MEASURED].
- Planned test suite: `docs/adr/_governance/check_adr_log.py`, `run_tests.py` TS-01…TS-10.
- Basis summary: `MEASURED: 21`, `MODEL: 30`, `FRONTIER: 5`.

## Context and Problem Statement

The source Report combines a rigorously checkable arithmetic core with several broad, unsettled syntheses [MODEL]:

1. **Checkable core.** Mayan digits are vigesimal with a quinary sub-structure; pure positional value is `Σᵢ dᵢ·20ⁱ`, while Long Count chronology replaces the third rank weight `400` with `360` and continues with `7,200` and `144,000` [MODEL]. The 260-day Tzolk'in and 365-day Haab' generate a 52-year Calendar Round; `lcm(260,365) = 18,980` is a finite arithmetic fact [MEASURED] (computed).
2. **Checkable fragments of Multiplicity.** `Λ_m = (Σ_{p∈P_N} 1/p)⁻¹` over a finite nonempty prime set is a well-defined positive rational; ancestral prime sieve membership is a modular congruence and therefore decidable; the CSL gate `σ ∈ {0,1}` has an idempotence and hard-stop law [MODEL].
3. **Unsettled or unbound material.** The Monster-module isomorphism for primes {2,3,5,7,11,13}, Langlands-prism spectral duality, Turing completeness of the 256 Odu of Ifa, the global commutation of the ethical tensor field, and any numeric value for `epsilon_curvature` are not established by the Report [FRONTIER].
4. **Governance friction.** Phase Mirror correctly demands that aspirational verbs become binding artifacts, but the Report leaves five safety gates and a curvature-breaker threshold partially unspecified; a written policy that fails to execute is not a control [MODEL].

Two failure modes dominate if the material is left as prose [MODEL]:

- **Pure-prose failure**: claims that are syntactically mathematical but have no kernel-checked referent and no falsification path.
- **Ungrounded-numerics failure**: Python-only checks over finite cutoffs that cannot detect an incorrect algebraic law (for example, hard-coding `400` where `360` is required).

Additionally, prior telemetry in the Report shows written governance policies coexisting with failing runtime gates; this decision therefore requires controls to be executable and fail-closed rather than declarative [MODEL].

## Decision Drivers

1. **Kernel-certifiable truth**: load-bearing arithmetic and algebraic claims must be checked by the Lean 4 kernel via LexLean, not asserted [MEASURED].
2. **Executable falsification**: each verified law must have a paired finite empirical test, so implementation drift is detected [MEASURED].
3. **Epistemic honesty**: unsettled claims must be visible, tagged, and inadmissible as premises [FRONTIER].
4. **Reproducible packaging**: the verified model must be the model that PrismPM compiles and attests [MODEL].
5. **Containment**: all production, build roots, reports, and hooks remain inside `/run/media/multiplic/AGI/prismagi/mount/MOONSHINE/mayan/` [MEASURED].
6. **Fail-closed governance**: unset thresholds must block release rather than silently pass [MODEL].

## Considered Alternatives

### Option 1: LexLean formal plane + Python empirical plane + PrismPM release plane (chosen)

- Pros: kernel-checked laws, executable finite cross-checks, attested release, explicit provenance; each failure mode above is covered by a distinct plane.
- Cons: three toolchains to maintain; larger initial scaffolding; every FRONTIER claim requires a witness file.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Keep the Report as prose and add a governance checklist only

- Pros: zero formalization cost; fast to publish.
- Cons: no falsification path; failures remain undetectable; repeats the documented pattern of policies that do not execute [MODEL].
- Rejected because: does not satisfy drivers 1–4.
- Basis: [MODEL]

### Option 3: Python empirical harness only

- Pros: rapid coverage of digit, calendar, and sieve computations; easy reporting.
- Cons: cannot prove injectivity, rank-weight identity, or hard-stop law; wrong axioms pass all finite tests [MEASURED].
- Rejected because: driver 1 is unmet.
- Basis: [MEASURED]

### Option 4: Direct Lean 4 without LexLean or PrismPM

- Pros: kernel checking without a closed-lexicon compiler; fewer dependencies.
- Cons: loses the canonical `.lex.tex` → IR → Lean pipeline, glossary-enforced term closure, lockfile semantics, and PrismPM release attestation used by the mature sibling projects [MODEL].
- Rejected because: drivers 3–4 are weakened and cross-project parity is lost.
- Basis: [MODEL]

## Decision

We adopt the dual-plane-plus-release architecture specified in the source plan for MAYA-MVG, with these binding sub-decisions:

1. **Formal plane.** Definitions and theorems are authored as closed-lexicon LexLean `.lex.tex` modules with glossary packages `mayan.vigesimal`, `mayan.calendar`, `mayan.multiplicity`, `mayan.governance`; language `1.0`, toolchain pinned to LexLean `0.4.4` (semantics `blake3:fe8a55ba…`) and Lean `v4.32.2` [MEASURED]. No `axiom`, `sorry`, `unsafe`, or `admit` is admitted.
2. **Formalization scope (MVP).** Four modules: `VigesimalCore` (INV-001/002), `LongCountCalendar` (INV-003/004/005), `MultiplicityAlgebra` (INV-006/007/008), `PhaseMirrorGovernance` (INV-009/010/011) [MODEL]. The exact correction `V_pure − V_lc = Σ_{i≥2} 2·20^{i−1}·dᵢ` and the Calendar Round identity `lcm(260,365)=18,980` are first-class theorems [MODEL].
3. **Quarantine rule.** The five FRONTIER items in the source plan's quarantine register are excluded as premises and each receives a written rejection witness [FRONTIER]. Ethical commutation is carried only as a theorem hypothesis, never a global fact [FRONTIER].
4. **Empirical plane.** Four Python suites and four scaling benchmarks mirror the formal modules one-to-one; paired Markdown/JSON reports and a canonical SHA-256 fingerprint are emitted on every run [MODEL].
5. **Governance semantics.** Governance records require a basis tag, a tension tag, and an Owner/Lever/Metric/Horizon quartet; the two-turn audit recursion bound is enforced by counter; the five Report safety gates form a conjunctive release predicate; the unset `epsilon_curvature` parameter evaluates to `false` [MODEL].
6. **Release plane.** PrismPM `0.5.0` compiles the certified root model in `src/Mayan.lex.tex`; `prismpm check`, `prismpm build`, and `prismpm verify` must pass before any release is recorded [MEASURED].
7. **Containment and immutability.** All files, build roots, logs, attestations, and hooks are created strictly under the target folder; the source Report is never modified [MEASURED].
8. **ADR lifecycle.** Decisions are append-only, sequentially numbered, and hash-locked on acceptance; changes require a superseding ADR [MODEL].

## Consequences

### Positive

- Every load-bearing claim is traceable: Report section → ADR → LexLean module → Lean attestation → test → PrismPM artifact [MODEL].
- The 360-vs-400 anomaly becomes a proved, testable identity instead of a prose footnote [MODEL].
- FRONTIER claims remain visible and cannot silently become axioms [FRONTIER].
- Governance gates become executable predicates with fail-closed defaults [MODEL].
- Clean reruns yield identical canonical fingerprints, eliminating false documentation drift [MEASURED].

### Negative

- Three toolchains and two lockfile families must be maintained and version-pinned [MEASURED].
- Additional effort is required to author rejection witnesses for every quarantined claim [MODEL].
- Numerical sweeps need explicit tolerances and arbitrary-precision integers to avoid false failures at large ranks [MEASURED].
- Acceptance was recorded by project-owner instruction; independent per-role sign-off remains a documented gap [MODEL].

### Neutral

- The source Report, its citations, and its historical claims are neither endorsed nor disproved by this decision; they remain inputs with their original basis [MODEL].
- No runtime agent, deployment, or network service is introduced [MODEL].
- ADR-0001 is non-theorem-shaped and carries no Lean attestation of its own [MEASURED].

## Verification

- `lexlean --version` and `prismpm --version` report the pinned versions and semantics digest (TS-01) [MEASURED].
- `lexlean fmt --check`, `lexlean lock --check`, `lake build`, `lexlean check --all`, `lexlean verify --all` exit 0 for every later theorem-shaped ADR (TS-02…TS-05) [MODEL].
- `python3 docs/adr/_governance/check_adr_log.py` exits 0 with this ADR conformant to all mandatory sections and basis tags (TS-06) [MODEL].
- `prismpm check` and `prismpm verify` exit 0 for the certified root model (TS-07) [MODEL].
- `python3 run_tests.py` and `python3 benchmark_mayan_scaling.py` pass their declared assertion counts and B1–B4 thresholds (TS-08/09) [MODEL].
- Paired reports are generated with a stable canonical fingerprint on an idempotent rerun (TS-10) [MEASURED].

## Promotion Criteria

1. Acceptance recorded by project-owner instruction on behalf of the named advisory roles; independent per-role sign-off remains a documented gap [MEASURED].
2. SHA-256 of the final ADR bytes is written to `docs/adr/_governance/accepted_hashes.json` and `check_adr_log.py` verifies it.
3. Toolchain pins and lockfiles exist under the target folder and TS-01/TS-02/TS-06 pass.
4. Quarantine register and rejection witnesses exist; no FRONTIER claim has been used as a premise.
5. PDR exit review is recorded in `reports/` inside the target folder [MEASURED].

## Links

- Source plan: [`../PLAN-formal-verification-lexlean-prismpm.md`](<../PLAN-formal-verification-lexlean-prismpm.md>) (§4, §5, §7, §8, §9).
- Source research: [`../../Mayan Math Multiplicity Governance Report.md`](<../../Mayan Math Multiplicity Governance Report.md>).
- ADR index: [`README.md`](README.md).
- Proposed successor records: ADR-0002 `VigesimalCore`, ADR-0003 `LongCountCalendar`, ADR-0004 `MultiplicityAlgebra`, ADR-0005 `PhaseMirrorGovernance`, ADR-0006 harness/CI, ADR-9999 PrismPM foundry surface.

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
