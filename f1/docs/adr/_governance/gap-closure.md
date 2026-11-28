# Gap-closure record format

**Schema:** `uor/f1-cube-gap-closure/v1`  
**Applies to:** the four ADR-0005 P3 entry gaps `GAP-1` … `GAP-4`.  
**Enforced by:** `scripts/check_gap_closures.py` in CI and pre-commit.

A gap is closed by evidence, not by narration. The format deliberately reuses the vote-record machinery: a dated Markdown record, a SHA-256 sidecar over the exact signed bytes, and detached signatures from every active key in `REVIEWERS.md`.

## File naming

`reviews/GAP-<n>-closure.md`, where `<n>` is `1` through `4`. Sidecar: `reviews/GAP-<n>-closure.md.sha256`. Signatures: `reviews/GAP-<n>-closure.md.<KEY_ID>.asc`.

## Required record fields

```text
Gap: GAP-1
Verdict: CLOSED
Date: YYYY-MM-DD
Reviewer: <identity exactly as in REVIEWERS.md>
Theorem: <fully qualified Lean theorem name>
Attestation: <path to generated attestation JSON>
Statement: <one-paragraph statement that was proved>
```

`Verdict` is governed by the gap:

- `GAP-1` (cube-face-lattice / square refinement) and `GAP-2` (geometric boundary decomposition) must be `CLOSED`: a named theorem and an existing attestation whose status is `AXIOM_CLEAN` and whose theorem list contains that name.
- `GAP-3` (fan/cone universal property) is `STATEMENT_ONLY` in P3: the statement is a deliverable, its proof is not. `Theorem: none` and `Attestation: none` are permitted.
- `GAP-4` (motive semantics) is `NON_GOAL` in P3: it is a named non-goal for a later ADR. `Theorem: none` and `Attestation: none` are permitted.

## Dependency direction

`GAP-2` is understood to require `GAP-1`: geometric boundary decomposition is stated on the refined face lattice, so the `GAP-2` closure record must name the `GAP-1` closure record in its `Statement`. Co-development is allowed, but `GAP-2` cannot close first.

## Verification

`scripts/check_gap_closures.py` checks the sidecar digest, every active reviewer signature, the field shape, the verdict/gap compatibility, the attestation status and theorem membership, and the `GAP-1` prerequisite for `GAP-2`. Missing GPG is a failure, never a skip. A closure record never promotes a claim by itself: claim promotion still requires the separate signed evaluation record enforced by `check_adr_log.py`.

The record, sidecar, signatures, and this format document are pinned in `tools.lock`; adding or changing one requires a same-change lock update. No accepted ADR body is edited to record a closure.
