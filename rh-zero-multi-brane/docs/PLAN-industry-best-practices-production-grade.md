# Plan: Industry-Best-Practice Production-Grade Development for RH-ZMB

**Date:** 2026-11-28
**Target:** `/run/media/multiplic/AGI/prismagi/mount/MOONSHOT/rh-zero-multi-brane`
**Governing ADR:** [`ADR-0009-adopt-industry-best-practices-production-grade.md`](adr/ADR-0009-adopt-industry-best-practices-production-grade.md)
**Related plans:** [`ADR Plan Production Grade.md`](ADR%20Plan%20Production%20Grade.md), [`PLAN-production-test-harness-benchmarks-ci-cd.md`](PLAN-production-test-harness-benchmarks-ci-cd.md), [`PLAN-trr-milestones-implementation.md`](PLAN-trr-milestones-implementation.md)

---

## 1. Executive summary

This plan upgrades RH-ZMB from a research scaffold with strong claims to a production-grade engineering system whose claims are bounded by reproducible evidence. The goal is **not** to assert that the Riemann Hypothesis has been proved. The goal is to make every mathematical, formal, computational, and release claim traceable, falsifiable, and limited to what its evidence supports. [MODEL]

The current repository has real engineering strengths: append-only ADRs, an epistemic basis taxonomy, separate formal and empirical planes, generated reports, locked toolchains, and a test harness. Those practices should be retained. [MEASURED]

A critical audit found three blocking adequacy defects. First, the advertised Néron–Severi matrix

```text
Q = [[0, 1, 1],
     [1, 0, 1],
     [1, 1, 2]]
```

is singular: row 3 equals row 1 plus row 2, `det(Q) = 0`, and `(1, 1, -1)` is a null vector. Its rank is 2, so a nondegenerate signature `(1, 2)` cannot be concluded from it. [MEASURED]

Second, `spec/adr/0004/F1Square.lex.tex` defines `neronpairing(d1, d2) = d1 + d2`, `ampleclass(d1, d2) = d1 + d2`, and `hodgeperp(d) = d`; its theorems establish reflexivity of those definitions. They do not encode the three-dimensional intersection matrix, nondegeneracy, Hodge negative-definiteness, or an RH implication. Kernel success proves the stated proposition, not mathematical adequacy. [MEASURED]

Third, the test suite checks selected finite vectors and internal identities. Passing those tests does not establish the full Hodge-index condition on `H^⊥`, and it does not establish that every non-trivial zeta zero lies on the critical line. The README's stronger equivalence and verification language currently outruns the evidence. [MEASURED]

The production-grade response is an evidence-gated development system: claim traceability, adequacy reviews, reproducible tooling, layered tests, fail-closed CI, immutable release evidence, and explicit stop conditions. Research hypotheses, including the RH bridge, remain `NOT_EVALUATED` until a precise theorem is proved and independently reviewed. [MODEL]

---

## 2. What production-grade means here

Production-grade RH-ZMB does not mean “RH has been solved.” It means: [MODEL]

1. **Reproducible:** a clean checkout can rebuild the same reports and artifacts from pinned tools and locked dependencies.
2. **Traceable:** every load-bearing claim maps to an ADR, a formal definition or theorem, an executable test, and a generated evidence record.
3. **Adequate:** a kernel-checked theorem is accepted only after review that the formal statement represents the intended mathematics.
4. **Falsifiable:** each hypothesis has negative controls, boundary cases, alternative-basis tests, and explicit retirement criteria.
5. **Fail-closed:** deterministic engineering gates block merges and releases on regression; exploratory numerical checks can be advisory until thresholds are accepted, then become blocking.
6. **Append-only:** accepted decisions are immutable; corrections are new ADRs that supersede earlier decisions.
7. **Honest:** generated tests, local attestations, and frontier hypotheses are described with their actual scope. No local check is called an external attestation.

---

## 3. Governance and source-of-truth model

### 3.1 Authoritative surfaces

| Surface | Authority | Rule |
| :--- | :--- | :--- |
| `docs/Riemann-zero-as-multi-brane.txt` | Research context only | Informative; never treated as proof. |
| `docs/adr/ADR-*.md` | Decisions and rationale | Append-only; accepted bodies are hash-locked. |
| `docs/adr/_governance/` | Governance rules | Basis taxonomy, phase gates, RAID, conformance checker. |
| `spec/adr/NNNN/*.lex.tex` | Formal definitions and theorems | Must be adequacy-reviewed before being cited as a mathematical result. |
| `tests/test_*.py` | Executable checks | Must report exactly what is checked; no RH claims from finite tests. |
| `run_tests.py`, `benchmark_rh_scaling.py` | Canonical runners | Emit paired Markdown and JSON evidence plus exit status. |
| `reports/` | Generated evidence | Timestamped, immutable per run; latest pointers are regenerated. |
| `artifacts/` | Build evidence | Content-addressed; never hand-edited. |
| `README.md` | Public state dashboard | Must reflect current evidence, not aspiration. |

### 3.2 Claim register

Introduce a machine-readable claim register (`reports/claim_register.json`) with one record per load-bearing claim: [MODEL]

```json
{
  "id": "C-XXX",
  "statement": "...",
  "basis": "MEASURED | MODEL | FRONTIER",
  "status": "PROVED | TESTED | OPEN | NOT_EVALUATED | RETRACTED",
  "adr": "ADR-XXXX",
  "formal_module": "...",
  "theorem": "...",
  "tests": ["test_id"],
  "adequacy_review": "reviews/YYYY-MM-DD-C-XXX.md | none",
  "falsifiers": ["..."],
  "scope": "..."
}
```

Initial register entries: [MEASURED]

| Claim ID | Claim | Current status | Required next evidence |
| :--- | :--- | :--- | :--- |
| `C-001` | `{F_h, F_v, Δ}` has rank 3 and `Q` has signature `(1, 2)`. | `RETRACTED` unless a new basis is specified | Resolve `Δ ∼ F_h + F_v`; recompute form; exact rank/signature test; superseding ADR. |
| `C-002` | The intersection pairing is negative-definite on the full `H^⊥`. | `OPEN` | Define full divisor space and complement; prove negative-definiteness or refute. |
| `C-003` | The geometry yields RH. | `NOT_EVALUATED` | Precise operator/domain/self-adjointness/spectral bridge theorem plus independent review. |
| `C-004` | Stirling bound improves the trivial `4^n` envelope. | `PROVED/TESTED` within its stated definitions | Keep scoped test; do not extend to RH implication. |
| `C-005` | Kernel attestations prove the intended F1-square geometry. | `RETRACTED` for current ADR-0004 spec | Encode actual matrix, hypotheses, and conclusion; adequacy review. |

### 3.3 Adequacy review

A formal proof is accepted only after a short written review answering: [MODEL]

1. What real mathematical object does each definition denote?
2. Which hypotheses are present, and which are missing?
3. Does the conclusion match the claim in the ADR and README?
4. Are there hidden identities or degenerate cases that make the theorem vacuous?
5. What counterexample would refute the intended claim?
6. Are axioms, `sorry`s, or unchecked imports absent?

Review outputs live in `reviews/` and are referenced from the claim register. ADR-0004's existing attestation remains historical; it is not a current adequacy certificate. [MEASURED]

---

## 4. Industry best practices to adopt

### 4.1 Change control

- Use trunk-based development with short-lived branches; open a PR for every change. [MODEL]
- Require at least one reviewer; require CODEOWNERS for `docs/adr/`, `spec/`, `tests/`, and `.github/`. [MODEL]
- Require a PR checklist: claim scope, ADR impact, test evidence, report regenerated, no new overclaim. [MEASURED]
- Protect `main`: no direct pushes, required checks, linear history, signed commits where available. [MODEL]
- Use conventional commit prefixes: `feat:`, `fix:`, `docs:`, `test:`, `ci:`, `refactor:`, `chore:`, `retract:`. [MODEL]
- Revert forward; never rewrite accepted ADR bodies or generated evidence to hide a failure. [MODEL]

### 4.2 Reproducible environments

- Add `pyproject.toml` and a hash-pinned lockfile for Python tooling. [MEASURED]
- Extend `tools.lock` to pin `python3`, `lean`, `lake`, `lexlean`, `prismpm`, and `npx prism-code` versions and digests. [MEASURED]
- Keep `lexlean.lock`, `lexlean.prism.lock`, `lake-manifest.json`, and `lean-toolchain` current; CI must run `--check` where supported. [MEASURED]
- Store all environment facts in each run report: OS, architecture, tool versions, git SHA, dirty-tree flag, seed. [MODEL]

### 4.3 Test strategy

| Layer | Scope | Blocking? | Notes |
| :--- | :--- | :--- | :--- |
| `TS-00` | Governance: ADR sections, basis counts, hash lock, links | Yes | `check_adr_log.py`. |
| `TS-01` | Toolchain pins and lock parity | Yes | Fail on drift. |
| `TS-02` | Unit tests for exact algebra and bounds | Yes | Use integers/rationals for intersection forms. |
| `TS-03` | Property tests: symmetry, rank, null space, basis invariance | Yes | Replace single-vector checks with quantified checks. |
| `TS-04` | Metamorphic tests: change basis/cutoff/seed; invariants must transform consistently | Yes | Detects accidental fit to one basis. |
| `TS-05` | Formal: `lexlean check`, `lexlean verify`, theorem-list diff | Yes | Prove the stated theorems; separately review adequacy. |
| `TS-06` | Cross-plane parity: Python and Lean definitions agree on finite instances | Yes | Uses generated fixtures, not manual prose. |
| `TS-07` | Numerical benchmarks with tolerances | Advisory until accepted | Promote to blocking after threshold ADR. |
| `TS-08` | Artifact verification and receipt drift | Yes | Fail if artifact does not match sources. |
| `TS-09` | Report emission and link integrity | Yes | Paired Markdown/JSON plus timestamped copies. |

Specific mathematical test repairs: [MEASURED]

- Rename or gate `test_orthogonal_complement_negative_definiteness` until it checks the entire complement, not one vector.
- Add a test that asserts `det(Q) = 0` and null space contains `(1, 1, -1)`; remove any claim of signature `(1, 2)` for the current three-class basis.
- Add exact-integer eigensignature tests over an independent basis after the divisor-class rank is resolved.
- Add negative controls: non-prime scaling index, alternate basis, and deliberately perturbed pairing; expected falsifiers must fail.
- Compare derived predictions against independent zeta-zero data at increasing cutoffs; finite agreement remains evidence about the model only.

### 4.4 Formal verification discipline

- Do not count reflexivity of a definition as a mathematical result. [MEASURED]
- Encode the real bilinear form as a matrix or explicit pairing over a typed divisor module. [MODEL]
- State nondegeneracy separately from negative-definiteness. [MODEL]
- State the RH bridge as its own theorem with named hypotheses; do not infer it from Hodge-index language. [MODEL]
- Every theorem in an ADR must have a claim ID and an adequacy review. [MEASURED]

### 4.5 CI/CD

Target workflow layout: [MODEL]

```text
.github/workflows/
├── pr-checks.yml           # TS-00..TS-04, TS-09; required on PRs
├── formal-verify.yml       # TS-05..TS-06; required on PRs touching spec/
├── benchmarks.yml          # TS-07; scheduled/manual, advisory initially
├── release.yml             # TS-08, tagged releases only
└── foundry-surface.yml     # repaired to use repository-relative paths
```

CI requirements: [MEASURED]

- Use pinned action SHAs, not mutable major tags.
- Stream a summary to `$GITHUB_STEP_SUMMARY`.
- Upload timestamped reports and logs as artifacts.
- Run on `ubuntu-latest` with a matrix only where toolchain behavior differs.
- Add concurrency cancellation for superseded PR runs.
- Treat artifact drift as a hard failure.
- Do not publish release claims from a PR run.

### 4.6 Documentation and release

- README must use relative links and a current-state table; remove absolute stale `file:///.../PROJECTS/...` links. [MEASURED]
- README must say `RH bridge: NOT_EVALUATED` until the bridge theorem exists and is reviewed. [MODEL]
- Generated reports are immutable evidence; do not hand-edit them. [MEASURED]
- Releases use semantic versioning and a generated `RELEASE_EVIDENCE.md` bundle: git SHA, tool digests, ADR hash manifest, test summaries, formal attestations, artifact digests, known limitations. [MODEL]
- `P0` means local build and verification only. External attestation requires a named external principal/key outside the repository, detached signature, external publication URL, and post-commit artifact hashes. [MODEL]

### 4.7 Security and supply chain

- Pin and hash dependencies; generate an SBOM for packaged releases. [MODEL]
- Use least-privilege CI tokens; no secrets available to fork PRs. [MODEL]
- Verify tool downloads by digest before use. [MEASURED]
- Separate mathematical evidence from platform evidence; a compiled crate is not a proof of mathematics. [MEASURED]

---

## 5. Mathematical repair sequence

This order is mandatory. Do not expand the model until the previous step has a recorded exit criterion. [MODEL]

### Step 1: Resolve divisor-class rank

- Decide whether `Δ = F_h + F_v` is a relation in the numerical divisor group or a genuinely independent object.
- If independent, redefine the basis and intersection numbers so the matrix is nondegenerate.
- If dependent, reduce to a rank-2 basis and abandon the `(1, 2)` claim.
- Exit: superseding ADR, exact rank computation, updated formal definitions, claim `C-001` settled.

### Step 2: Prove the Hodge condition for the actual model

- Specify the complete divisor space, bilinear pairing, ample class, and full `H^⊥`.
- Prove negative-definiteness analytically or via a rigorously justified theorem.
- Test all basis directions and falsifiers; remove single-vector success messages.
- Exit: claim `C-002` becomes `PROVED` or `REFUTED` with reviewed theorem and tests.

### Step 3: Encode the real mathematics in Lean

- Replace identity-only definitions with the actual matrix/bilinear form and hypotheses.
- Prove nondegeneracy, signature where applicable, and Hodge sign invariance.
- Record an adequacy review for each theorem.
- Exit: claim `C-005` settled; ADR-0004 is superseded, not edited.

### Step 4: Construct the RH bridge

- Define the operator, domain, self-adjointness conditions, spectral correspondence, and zero-location implication.
- State one precise theorem: hypotheses → critical-line conclusion.
- Identify any theorem imported from external literature and cite it exactly.
- Exit: claim `C-003` is either `PROVED` after review or remains `NOT_EVALUATED`.

### Step 5: Run discriminating tests

- Increase prime cutoffs; compare with independently computed zeta-zero data.
- Compare against non-prime and alternate-basis constructions.
- Attempt falsification before claiming predictive value.
- Exit: report with confidence bounds, tolerances, seeds, and negative results recorded.

---

## 6. Roadmap and exit criteria

| Phase | Work | Exit criteria |
| :--- | :--- | :--- |
| **P0 — Evidence freeze** (days 0–3) | Publish this plan and ADR-0009; add RAID-006..009; mark `C-001`, `C-002`, `C-003`, `C-005` appropriately; correct README overclaims; fix Hodge test names/messages. | ADR checker green; README no RH-proof or Hodge-verified claim; claim register present. |
| **P1 — Engineering baseline** (week 1) | `pyproject.toml`, hash-pinned tools, PR template, CODEOWNERS, branch protection, CI `pr-checks.yml`, repaired paths in `foundry-surface.yml`. | Clean checkout reproduces all deterministic gates; PR checks required. |
| **P2 — Math repair** (week 2) | Resolve rank/basis; exact linear algebra tests; superseding ADR; formal encoding of actual pairing. | `C-001` settled; no singular matrix described as signature `(1, 2)`. |
| **P3 — Hodge and bridge** (weeks 3–4) | Full complement proof; RH bridge theorem or explicit non-evaluation; metamorphic/negative-control tests. | `C-002` settled; `C-003` either proved with review or `NOT_EVALUATED`. |
| **P4 — Release** | Versioned release bundle; formal attestations; artifact digests; independent review; SOW gate. | Release evidence complete; limitations stated; no external claim without external evidence. |

Stop conditions: [MODEL]

- Rank unresolved → stop before Hodge/RH claims.
- Formal statement inadequate → stop before citing proof.
- Negative control unexpectedly passes → investigate before proceeding.
- CI dependency drift → stop and repair before merging.
- README/ADR/test language conflicts → treat documentation as failing evidence.

---

## 7. Definition of done

A change is production-ready only when all of the following hold: [MEASURED]

- [ ] ADR impact recorded; accepted ADRs unchanged except by supersession.
- [ ] Claim register updated; no claim outruns its evidence.
- [ ] Formal modules check and verify under pinned toolchain.
- [ ] Adequacy review recorded for any new theorem.
- [ ] Unit, property, metamorphic, and cross-plane tests pass.
- [ ] Negative controls behave as expected.
- [ ] Paired Markdown/JSON reports and timestamped artifacts generated.
- [ ] CI required checks pass; advisory results annotated, not hidden.
- [ ] README current-state table and links updated.
- [ ] Release bundle regenerated for tagged releases.

---

## 8. Immediate remediation checklist

1. Create ADR-0009 and this plan. [MEASURED]
2. Add RAID-006 (singular matrix/signature claim), RAID-007 (formal adequacy gap), RAID-008 (README overclaim), RAID-009 (CI path/receipt drift risk). [MEASURED]
3. Add `reports/claim_register.json`; mark RH bridge `NOT_EVALUATED`. [MODEL]
4. Change Hodge test messages from “Hodge verified” to “selected vector check only” until full complement proof exists. [MEASURED]
5. Replace stale absolute links in README with relative links. [MEASURED]
6. Add PR template, CODEOWNERS, and `pyproject.toml` as the first P1 changes. [MODEL]

---

## 9. Guiding rule

Do not weaken a check to make it pass, and do not strengthen prose beyond what a check establishes. State the mathematical object, prove the statement, test the falsifiers, review the adequacy, then publish the claim at its proper scope. [MODEL]
