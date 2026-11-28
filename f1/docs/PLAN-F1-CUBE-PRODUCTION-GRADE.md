# Production-Grade Plan for the F₁-Cube Formulation

**Date:** 2026-11-28
**Target repository:** `/run/media/multiplic/AGI/prismagi/mount/MOONSHOT/f1`
**Source formulation:** [`docs/F1 Cube Formulation.txt`](<F1%20Cube%20Formulation.txt>)
**Decision log:** [`docs/adr/README.md`](adr/README.md)
**Scope boundary:** all production work, generated evidence, and governance records remain inside this repository. No files outside `MOONSHOT/f1` are created or modified.

---

## 1. Executive summary

This plan turns the F₁-cube formulation in `docs/F1 Cube Formulation.txt` into an auditable, production-grade formalization program. It extends the existing F₁-square work from a two-dimensional surface to the arithmetic three-fold

```text
Spec ℤ ×_{𝔽₁} Spec ℤ ×_{𝔽₁} Spec ℤ
```

and requires a formally checked equivalence with the toric/polytope model determined by the normal fan of the standard 3-cube in `ℤ³`. [MODEL]

The repository already supplies a strong baseline: a pure Lean 4 proof layer, a pinned Lean/UOR toolchain, a mechanized honesty audit, and CI. The plan preserves that baseline and extends it rather than replacing it. [MEASURED]

The plan is blueprint-driven, modular, axiom-hygienic, reproducibly pinned, dual-layer tested, and release-gated. It does not assert that the F₁-cube proves the Riemann Hypothesis; RH remains open and all bridge claims remain `NOT_EVALUATED` until a genuine audited proof exists. [MODEL]

The ADR series records one governance decision and one decision per phase:

| ADR | Phase | Decision |
| :--- | :--- | :--- |
| [0001](adr/ADR-0001-adopt-append-only-verification-bound-adr-practice.md) | Governance | Append-only, verification-bound ADR practice |
| [0002](adr/ADR-0002-adopt-claim-discipline-and-phase-gates.md) | Governance | Claim discipline and phase gates |
| [0003](adr/ADR-0003-adopt-blueprint-driven-f1-cube-scaffolding.md) | Phase 0 | Blueprint and pinned project scaffolding |
| [0004](adr/ADR-0004-adopt-dual-arithmetic-toric-formulation.md) | Phase 1 | Dual arithmetic/toric formulation and equivalence gate |
| [0005](adr/ADR-0005-adopt-staged-integration-from-f1-cube-to-f1-square.md) | Phase 2 | Cube-to-square integration theorems |
| [0006](adr/ADR-0006-adopt-sorry-free-dual-layer-ci.md) | Phase 3 | Sorry-free CI and comprehensive testing |
| [0007](adr/ADR-0007-adopt-versioned-release-and-maintenance.md) | Phase 4 | Versioned release and maintenance |

---

## 2. Baseline and non-negotiable constraints

The existing repository has: [MEASURED]

- Lean toolchain `leanprover/lean4:v4.16.0` pinned in `lean-toolchain`.
- UOR-Framework `v0.5.2` pinned through `lake-manifest.json`.
- A genuine proof layer under `F1Square/`, built without Mathlib.
- `scripts/honesty_audit.sh`, which runs `lake build`, checks theorem coverage in `scripts/audit_axioms.lean`, rejects `sorryAx`, `Lean.ofReduceBool`, and `trustCompiler`, and enforces the axiom subset `{propext, Quot.sound}`.
- `.github/workflows/ci.yml`, which runs the build and honesty audit.
- A staged roadmap in `ROADMAP.md` that keeps `hodgeIndexHolds` and `liPositivityHolds` at `none`.

Non-negotiable constraints: [MODEL]

1. Do not weaken the existing axiom gate; the source formulation's `{propext, Classical.choice, Quot.sound}` ceiling is not a license to reintroduce choice because the repository already enforces the stricter `{propext, Quot.sound}` subset.
2. Do not edit accepted ADR bodies; corrections require a new superseding ADR.
3. Do not claim the F₁-cube equivalence, boundary decomposition, or RH implication before an audited Lean proof exists.
4. Do not hand-edit generated reports or attestations.
5. Do not create production files outside this repository.

---

## 3. Quality attributes and engineering practices

| Attribute | Practice | Evidence |
| :--- | :--- | :--- |
| Reproducibility | Pin Lean, UOR dependency, Python, and action digests; record environment in every report. | `lean-toolchain`, `lake-manifest.json`, `tools.lock`, run reports. |
| Traceability | Map every claim to ADR, blueprint item, Lean declaration, test, and attestation. | `reports/f1_cube_claim_register.json`. |
| Mathematical adequacy | Separate kernel success from whether the statement represents the intended object. | `reviews/` records linked from the claim register. |
| Axiom hygiene | Every public theorem is audited with `#print axioms`; no `sorry`, `native_decide`, or stray axioms. | `scripts/honesty_audit.sh`. |
| Fail-closed delivery | Required PR checks fail on governance drift, build failure, theorem-list drift, or axiom drift. | `.github/workflows/` required checks. |
| Fast feedback | Pre-commit runs formatting, lightweight lint, claim/ADR checks, and fast unit tests. | `.githooks/pre-commit`. |
| Comprehensive verification | CI runs full `lake build`, honesty audit, blueprint link check, tests, and docs build. | `.github/workflows/ci.yml`. |
| Release discipline | Semantic versioning, generated docs, release evidence bundle, dependency-update compatibility check. | `CHANGELOG.md`, `RELEASE_EVIDENCE.md`. |

---

## 4. Source-of-truth map

| Surface | Authority | Rule |
| :--- | :--- | :--- |
| `docs/F1 Cube Formulation.txt` | Source formulation | Informative source for the program; not proof. |
| `docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md` | Master execution plan | Describes phases, gates, and evidence obligations. |
| `docs/adr/` | Decision log | Append-only; accepted bodies are hash-locked. |
| `docs/blueprint/` | Mathematical blueprint | LaTeX source with `\lean{}` and `\uses{}` links. |
| `F1Cube/` | Lean implementation | Pure Lean 4 modules for the cube; theorem-shaped ADRs point here. |
| `tests/` | Executable checks | Unit, property, integration, and metamorphic checks. |
| `reports/f1_cube/` | Generated evidence | Timestamped Markdown/JSON reports; never hand-edited. |
| `scripts/honesty_audit.sh` | Axiom verifier | Authoritative gate for proof-layer hygiene. |

---

## 5. Phase gates

| Gate | ADR | Mathematical criteria | Software/evidence criteria | Exit state |
| :--- | :--- | :--- | :--- | :--- |
| **P0 — Blueprint & Scoping** | 0003 | Blueprint defines affine `AF₁³` and toric-polytope perspectives; every definition and theorem has `\lean{}` and `\uses{}`. | Template initialized, toolchain pinned, smoke file builds green, ADR checker passes. | `P0` closed. |
| **P1 — Core Formulation** | 0004 | Arithmetic cube and toric cube definitions compile; equivalence theorem stated faithfully. | Module boundaries, golden fixtures, and cross-model normalization checks pass. Equivalence remains `Proposed` until attested. | Definitions green; equivalence open or proved with attestation. |
| **P2 — Integration & Theorems** | 0005 | Face/edge/vertex theorems relate cube to square; cycle and motive foundations defined without smuggling. | Integration tests, metamorphic basis checks, axiom audit, and theorem-list diff pass. | Structural theorems attested or explicitly open. |
| **P3 — Production Hardening** | 0006 | No new axiom dependencies; all public theorems audited. | Fast hook under 30s, full CI green, zero `sorry`, coverage threshold met. | Production gate green. |
| **P4 — Release & Maintenance** | 0007 | Documentation matches proved declarations; limitations stated. | Tagged release, generated docs deployed, release evidence bundle, dependency compatibility check. | Release accepted or maintenance iteration opened. |

---

## 6. Proposed module layout

The following layout is created only as the phases are executed. It is inside this repository.

```text
MOONSHOT/f1/
├── docs/
│   ├── F1 Cube Formulation.txt          # source formulation, immutable
│   ├── PLAN-F1-CUBE-PRODUCTION-GRADE.md # this plan
│   ├── adr/                             # append-only decision log
│   └── blueprint/                       # leanblueprint source and generated site
├── F1Cube/                              # new pure Lean 4 proof layer
│   ├── Arithmetic/SpecZProduct.lean     # Spec ℤ triple product model
│   ├── Toric/NormalFan.lean             # ℤ³ cube fan/polytope model
│   ├── Equivalence/Cube.lean            # arithmetic ↔ toric equivalence
│   ├── Integration/Faces.lean           # face/edge/vertex lattice
│   ├── Cycles/Fundamentals.lean         # higher cycles and motive scaffolding
│   └── Smoke.lean                       # Phase 0 green-build witness
├── tests/f1_cube/                       # unit/property/integration tests
├── reports/f1_cube/                     # timestamped generated evidence
├── reviews/                             # mathematical adequacy reviews
└── scripts/                             # audit and report generators
```

The existing `F1Square/` tree remains untouched except for additive integration modules that import it. No existing proof is rewritten to force a result. [MODEL]

---

## 7. Claim register

Initialize `reports/f1_cube_claim_register.json` with these entries:

| Claim ID | Statement | Initial status |
| :--- | :--- | :--- |
| `F1C-001` | The arithmetic triple product `Spec ℤ ×_{𝔽₁} Spec ℤ ×_{𝔽₁} Spec ℤ` is formally defined. | `NOT_EVALUATED` |
| `F1C-002` | The toric normal-fan model of the standard 3-cube in `ℤ³` is formally defined. | `NOT_EVALUATED` |
| `F1C-003` | Arithmetic and toric models are equivalent in the F₁ framework. | `NOT_EVALUATED` |
| `F1C-004` | The cube boundary decomposes into F₁-squares with a face/edge/vertex lattice. | `NOT_EVALUATED` |
| `F1C-005` | Foundational higher-cycle and motive operations are formalized. | `NOT_EVALUATED` |
| `F1C-006` | All F₁-cube public theorems are axiom-clean under the repository gate. | `MEASURED` only for existing `F1Square/`; `NOT_EVALUATED` for `F1Cube/`. |
| `F1C-007` | The F₁-cube yields any RH implication. | `NOT_EVALUATED` |

Status transitions require a linked attestation or a recorded retraction. Finite numerical agreement never promotes a frontier claim to proved. [MODEL]

---

## 8. Testing and verification strategy

### 8.1 Fast local layer

- Formatting and lint checks that do not build the full proof layer.
- ADR conformance and basis-tag check.
- Claim-register schema and link check.
- Fast unit tests for cube-face combinatorics and normalization.
- Target runtime: under 30 seconds.

### 8.2 Comprehensive CI layer

- Full `lake build` of `F1Square` and `F1Cube`.
- `scripts/honesty_audit.sh` extended to cover `F1Cube/`.
- Blueprint `\lean{}` target existence and `\uses{}` dependency consistency.
- Unit tests: individual definitions and lemmas.
- Property tests: associativity, commutativity, idempotence, and lattice identities.
- Integration tests: arithmetic/toric/square modules compose correctly.
- Metamorphic tests: relabelling cube axes preserves theorem shape.
- Theorem-list diff: any new public theorem must appear in `scripts/audit_axioms.lean`.
- Docs build and generated report parity.

### 8.3 Sorry-free policy

A `sorry`, `native_decide`, `trustCompiler`, or un-audited public theorem in `F1Cube/` fails CI. The honesty gate is a verifier, not a prohibition: it prevents false assurance while allowing genuine proofs. [MEASURED]

---

## 9. RAID register seeds

| ID | Type | Description | Basis | Status | Mitigation | Gate |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| RAID-F1C-001 | Risk | Arithmetic/toric equivalence is stated but not proved. | `FRONTIER` | Open | Keep ADR-0004 Proposed; attestation required before acceptance. | P1 |
| RAID-F1C-002 | Risk | Cube boundary decomposition does not reduce cleanly to square faces. | `FRONTIER` | Open | State falsifiers first; test all faces/edges/vertices; ADR-0005 Proposed. | P2 |
| RAID-F1C-003 | Risk | New theorems reintroduce `Classical.choice`. | `MEASURED` | Open | Extend honesty audit; fail on non-minimal axioms. | P3 |
| RAID-F1C-004 | Issue | Source doc's axiom ceiling is weaker than the repository gate. | `MEASURED` | Closed by policy | Adopt stricter repository subset; see ADR-0006. | P3 |
| RAID-F1C-005 | Risk | Documentation drifts from proved declarations. | `MODEL` | Open | Blueprint link checker and theorem-list diff. | P4 |
| RAID-F1C-006 | Risk | F₁-cube results are misread as RH progress or proof. | `FRONTIER` | Open | Claim register; ADR-0002; keep RH bridge `NOT_EVALUATED`. | All |

---

## 10. Definition of done

A phase is done only when: [MEASURED]

- [ ] Its ADR status and attestation match the evidence.
- [ ] Blueprint entries resolve to real Lean declarations.
- [ ] All new public theorems are audited by `#print axioms`.
- [ ] Required tests and CI checks pass on a clean checkout.
- [ ] Generated reports and claim register are refreshed.
- [ ] README and phase-gate tables reflect the current state.
- [ ] No claim exceeds its tagged basis and status.

---

## 11. Immediate execution order

1. Ratify ADR-0001 and ADR-0002; create the ADR index, template, governance checker, and claim register.
2. Execute ADR-0003: create blueprint skeleton, pinned config, `F1Cube/Smoke.lean`, and P0 CI check.
3. Open ADR-0004 as `Proposed`; implement both models and the equivalence statement; do not accept until attested.
4. Open ADR-0005 as `Proposed`; add face/edge/vertex and cycle scaffolding with falsifier tests.
5. Execute ADR-0006 before any phase is marked production-ready.
6. Execute ADR-0007 only after P0–P3 evidence is green.

---

## 12. Guiding rule

Do not weaken an axiom gate to make a theorem pass, and do not promote a blueprint intention into a proof. State the object, formalize it, audit the axioms, test the composition, then publish the claim at its evidenced scope. [MODEL]
