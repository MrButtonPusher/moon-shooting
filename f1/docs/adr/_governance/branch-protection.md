# Branch protection requirement

**Applies to:** default branch `main` of `PrimeMateriaCommons/moon-shooting` (formerly `MrButtonPusher/moon-shooting`; GitHub redirects the old name to the current one)  
**Status:** `CLOSED` (verified by authenticated GitHub API on 2026-11-28 at the canonical repository path)  
**CI check name:** `CI`  
**Workflow location:** GitHub only discovers workflows at the repository root, so [`../../../../.github/workflows/ci.yml`](../../../../.github/workflows/ci.yml) mirrors the authoritative [`f1/.github/workflows/ci.yml`](../../../.github/workflows/ci.yml) with `working-directory: f1` and `lake-package-directory: f1`. The mirror reports the required `CI` context without moving F₁ production out of `f1/`.  
**Visibility decision:** public, chosen by the repository owner on 2026-11-28. The earlier `403 — Upgrade to GitHub Pro or make this repository public` is resolved; `gh api repos/PrimeMateriaCommons/moon-shooting --jq '.private'` returns `false`. The tradeoff (publication of the formulation document, claim register, and governance record) was accepted explicitly. The repository transfer to `PrimeMateriaCommons` occurred after that decision and does not change it.

## Verified server-side settings

`gh api repos/PrimeMateriaCommons/moon-shooting/branches/main/protection` returned HTTP 200 with:

| Setting | Verified value |
| :--- | :--- |
| `required_status_checks.strict` | `true` (branches must be up to date) |
| `required_status_checks.contexts` | `["CI"]` |
| `required_pull_request_reviews` | present; `dismiss_stale_reviews: true`, `required_approving_review_count: 0` |
| `enforce_admins.enabled` | `true` |
| `required_linear_history.enabled` | `true` |
| `allow_force_pushes.enabled` | `false` |
| `allow_deletions.enabled` | `false` |

The approving-review count is zero because GitHub does not allow self-approval and this repository currently has one authenticated maintainer identity; a pull request is still mandatory, and stale-review dismissal is active. If a second GitHub identity is added, raise this count to at least one in the same change that records the reviewer.

The `CI` context covers ADR conformance, tools-lock verification, the governance negative tests, gap-closure and signed tree-binding verification, vote-record and tag-chain verification, blueprint links, both Lean builds from the vendored `uor` dependency, the honesty audit, the P1/P2/GAP-1/GAP-2 attestations, the P2 tests, generated-artifact byte-identity, and the forbidden-marker gate. The pre-commit hook remains a courtesy fast loop, not the merge guarantee.

## Residual: server-side required signatures

`PUT /branches/main/protection/required_signatures` returns 404 on this plan, and the protection payload reports `required_signatures.enabled: false`. Server-side signature enforcement is therefore **not claimed**. The signature policy is stated explicitly in [`voting.md`](voting.md): acceptance requires a valid signature from a fingerprint pinned in [`REVIEWERS.md`](../../REVIEWERS.md), and GPG web-of-trust status is not part of the criterion. The acceptance commit is signed, every vote record carries detached signatures from all active reviewers, and the clean-clone public-only replay verifies all of them.

## Compensating control: signed gate-closure tags

The generated-artifact diff check catches **forward drift** in the current tree. It does not detect a force-push that rewrites attestation history. The compensating control is a signed tag at each gate closure:

- `p2-scaffold-closure`, `adr-0008-scope-acceptance`, `p1-p2-closure`, and `p3-gaps-closure` are annotated tags; all four are pushed and verified remotely. `p3-gaps-closure` marks the signed GAP-1…GAP-4 gap-closure state, not P3 entry.
- The signing key is `0DF0F0CBBCA15DF6`, registered in [`REVIEWERS.md`](../../REVIEWERS.md); CI imports the pinned public bundle from [`governance/reviewer-keys.asc`](../../governance/reviewer-keys.asc).
- CI runs `scripts/check_gate_tag_chain.py` on every run. A tag must exist, be annotated, carry a verified signature from the registered key, and point to a commit that is an ancestor of HEAD. `tests/governance/test_tag_chain_ancestry.py` proves both directions: a non-ancestor is rejected, and an ancestor that is not equal to HEAD is accepted by the ancestry check.

With server-side protection now active, the tag chain is a history-rewrite detector in depth, not the only control. Force-push and deletion are independently blocked by GitHub.
