# Contributing under ADR-0001

This repository uses an **append-only, verification-bound decision log** at [`docs/adr/`](docs/adr/README.md). ADR-0001 is the governing process decision; this file is the contributor-facing summary, not a new decision.

## Non-negotiable rules

1. **Append only.** Never edit an accepted ADR body. Corrections require a new sequentially numbered ADR that declares `supersedes`. Accepted digests are locked in [`accepted_hashes.json`](docs/adr/_governance/accepted_hashes.json).
2. **Use the template.** Start from [`TEMPLATE.md`](docs/adr/TEMPLATE.md) and keep all required sections.
3. **Tag every substantive claim** as `[MEASURED]`, `[MODEL]`, or `[FRONTIER]`, and make the frontmatter `Basis summary` match the inline counts exactly.
4. **Theorem-shaped ADRs stay `Proposed`** until `lexlean_module` is attested by an existing report named in `attestation`. Non-theorem ADRs are `Accepted`.
5. **Keep RH open.** No ADR, test, or documentation change may assert a Riemann Hypothesis proof or promote a finite numerical check into a universal claim.
6. **Keep the axiom gate strict.** Do not reintroduce `Classical.choice` or weaken the `{propext, Quot.sound}` subset enforced by [`scripts/honesty_audit.sh`](scripts/honesty_audit.sh). `Quot.sound` is baseline-allowed; `[propext]`-only theorems must be enumerated by fully-qualified name in [`FORBIDDEN_AXIOMS.md`](FORBIDDEN_AXIOMS.md) §6, never inherited from a directory. The policy, checker, and audit scripts are pinned in [`tools.lock`](tools.lock).
7. **Stay inside scope.** Read [`NON_GOALS.md`](NON_GOALS.md) before proposing a new theorem or claim. Passing a gate never expands the scope.
8. **Respect branch protection.** The pre-commit hook is a courtesy fast loop; the merge guarantee is hosting-platform protection, currently `OPEN — mitigated by signed gate-closure tags` as documented in [`branch-protection.md`](docs/adr/_governance/branch-protection.md).

## Governance authorization

The CI/honesty/test wiring in this repository is implementation of the already-`Accepted` non-theorem decisions **ADR-0006** (dual-layer CI, axiom hygiene, comprehensive testing) and **ADR-0007** (versioned release and maintenance controls). The later governance, policy, reviewer-registry, claim-schema, and tag-chain artifacts are explicitly cited by **ADR-0008**, which amends ADR-0006's scope without editing its accepted body. It is therefore implementation under accepted decisions, not implementation-before-acceptance. No accepted ADR body has been edited; this section is the contributor-facing map.

## Adding or correcting an ADR

1. Copy `docs/adr/TEMPLATE.md` to `docs/adr/ADR-NNNN-short-title.md` using the next free number.
2. Fill the frontmatter and all sections; add the record to [`docs/adr/README.md`](docs/adr/README.md) and update its status counts.
3. If the ADR is accepted and non-theorem, add its SHA-256 to `accepted_hashes.json`:

   ```sh
   sha256sum docs/adr/ADR-NNNN-short-title.md
   ```

4. If the ADR supersedes an earlier one, set `supersedes` in the new record and `superseded_by` in the new record only; the old accepted body remains byte-identical.
5. Run the governance gate locally and make sure CI runs it too:

   ```sh
   python3 docs/adr/_governance/check_adr_log.py
   ```

## Claim promotion and phase gates (ADR-0002)

The machine-readable register is [`reports/f1_cube_claim_register.json`](reports/f1_cube_claim_register.json). It is the only place where claim status changes. Its typed schema is [`claim-register-schema.md`](docs/adr/_governance/claim-register-schema.md): every claim carries `evaluation_status` and non-promoting `evidence_links`. Any status other than `NOT_EVALUATED` requires a reviewer listed in [`REVIEWERS.md`](REVIEWERS.md), a matching key ID, a dated evaluation record, its SHA-256, and a detached signature. `F1C-004` and `F1C-005` additionally require a named gap-closure record.

| Status | Meaning | Required evidence |
| :--- | :--- | :--- |
| `NOT_EVALUATED` | No evidence yet; the default for frontier claims. | None. |
| `OPEN` | Statement is precise and falsifiers are named, but unproved. | Falsifiers and linked ADR. |
| `TESTED` | Executable checks exist. | At least one existing test path; finite checks only. |
| `PROVED` | Kernel-attested theorem. | Existing attestation file, axiom audit, adequacy review. |
| `RETRACTED` | Claim withdrawn or superseded. | New ADR or recorded evidence in `note`. |

Rules:

1. Never promote `[FRONTIER]` to `[MEASURED]` without a kernel attestation.
2. `F1C-007` (RH bridge) is permanently `NOT_EVALUATED` unless a separate audited proof is supplied; the checker rejects any attestation on it.
3. Every claim keeps an ADR link, a basis, named falsifiers, and `tests`/`attestation` fields even when empty or `null`.
4. Every `evidence_links` entry must set `promotes_claim: false`. A passing test, attestation, or finite computation is evidence that a check ran; it is not a review and never promotes a claim.
5. Adequacy reviews live in [`reviews/`](reviews/README.md) and use the [review template](reviews/ADEQUACY_REVIEW_TEMPLATE.md). A review must name a registered reviewer, carry a `YYYY-MM-DD` date, and be signed; its SHA-256 is pinned in the register. A bare JSON reviewer name is self-assertable and is rejected.
6. `F1C-004` and `F1C-005` are gap-locked: passing tests or a review are not enough. Promotion requires a named gap-closure record covering all four P2 gaps, as required by ADR-0005's P3 entry conditions.

Phase gates are defined in [`phase_gates.json`](docs/adr/_governance/phase_gates.json) and evaluated by:

```sh
python3 docs/adr/_governance/check_phase_gates.py
python3 docs/adr/_governance/check_phase_gates.py --strict  # blocks only on governance-blocked gates
```

A gate closes only when its governing ADR is `Accepted` **and** every mathematical and evidence artifact exists. `OPEN` is an explicit not-yet-started state: it warns under `--strict` but does not fail. Only `BLOCKED_BY_ADR` and `BLOCKED_BY_OTHER` fail strict mode. This keeps P3/P4 `OPEN` visible without making them look non-compliant after P1/P2 acceptance.

## Automated enforcement

- **Pre-commit:** ADR conformance runs first, then the phase-gate report is regenerated, then the existing test and honesty gates run.
- **CI:** `.github/workflows/ci.yml` runs the governance checks, the Lean builds, the honesty audit, both attestations, and the P2 data tests on every push and pull request.
- **Tools lock:** `check_tools_lock.py` verifies every pinned file digest. Changing a pinned policy, checker, audit script, reviewer registry, or public-key bundle requires a new ADR and a same-change `tools.lock` update. `REVIEWERS.md` and `governance/reviewer-keys.asc` are mandatory lock entries.
- **Fail-closed claim promotion:** non-`NOT_EVALUATED` claims require a registered reviewer, a SHA-256-bound dated record, and a detached signature verified by `gpg` against that reviewer's registered fingerprint. Missing `gpg` is a CI failure, not a skip.
- **Signed-tag chain:** CI fetches all tags, imports the pinned reviewer public keys, and runs `scripts/check_gate_tag_chain.py`. A required tag must exist, be annotated, have a verified reviewer signature, and point to an ancestor of HEAD. A non-ancestor tag fails even before signature checking.
- **Governance rule tests:** `tests/governance/` negative-tests missing-GPG promotion, strict `OPEN` semantics, non-ancestor tags, and deterministic bootstrap timestamps. They run in both pre-commit and CI.
- **Voting:** acceptance votes follow [`voting.md`](docs/adr/_governance/voting.md): two registered reviewers sign records, the acceptance commit and `accepted_hashes.json` land together, and a new signed tag extends the chain.
- **Deterministic artifacts:** generators use `SOURCE_DATE_EPOCH` when set. Otherwise they read the `generated` field from the **committed** [`tools.lock`](tools.lock), so a fresh checkout is stable without extra env setup; a true bootstrap with no lock uses the fixed epoch `1970-01-01T00:00:00+00:00`. Pre-commit and CI use the same fallback. CI regenerates reports and fails on `git diff --exit-code -- reports/ tools.lock`, plus a `git status --porcelain` check scoped only to `reports/` and `tools.lock`, so committed reports must be byte-identical to regenerated output without failing on unrelated scratch files. `tests/governance/test_bootstrap_timestamp.py` proves all three paths.
- **Replay prerequisite — Lean dependency cache:** the attestation generators invoke `lake env lean`, which needs the pinned `uor` dependency under `f1/.lake/packages/uor`. Its exact provenance is `lake-manifest.json` (`uor`, rev `392c7f91e202cf7d119997ac14497444416ed2ce`, `inputRev: v0.5.2`); that manifest is itself digest-pinned in [`tools.lock`](tools.lock). A clean clone therefore needs either network access to fetch that pinned revision or a byte-identical copy of `f1/.lake` from an attested environment. The cache is an environment artifact, not tracked source: copying it changes no governance digest, and no generator may fall back to cached output when `lake` is unavailable.
- **ADR checker scope:** numbering, source-plan links, required sections, basis counts, attestation bindings, accepted-body hashes, manifest freshness, claim IDs/statuses/bases, test and attestation paths, RH bridge lock, and README links.
- **Gate checker scope:** ADR acceptance state plus every mathematical and evidence requirement listed in `phase_gates.json`; outputs paired `PHASE_GATES_LATEST.md` / `.json` reports.
- **Blueprint checker scope:** every `\lean{}` target resolves or is a declared P1/P2 requirement, every `\uses{}` label exists, and the dependency graph is acyclic; outputs `P0-blueprint-links.md` / `.json`.
- **F1Cube attestation:** CI regenerates `reports/f1_cube/0004-Cube-verify.json` from `scripts/audit_f1cube.lean`. It certifies axiom hygiene of asserted Phase 1 theorems only; it never asserts that `CubeEquivalenceStatement` is inhabited.
- **F1Cube integration attestation:** CI regenerates `reports/f1_cube/0005-Faces-verify.json` from `scripts/audit_f1cube_integration.lean`. It certifies all public F1Cube theorems through Phase 2, but never asserts boundary decomposition, lattice refinement, or a cycle-to-RH implication.
- **F1Cube data-level tests:** `tests/f1_cube/` checks counts, incidence, and metamorphic relabeling over scaffolding data. These are falsifier checks, not geometric proofs; generated reports keep all claims `NOT_EVALUATED`.

A governance failure is blocking. Do not bypass it by editing accepted history or by deleting a failing check.
