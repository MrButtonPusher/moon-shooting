# Reviewer key registry

A JSON `evaluation_reviewer` string is self-assertable. A claim may leave `NOT_EVALUATED` only when the reviewer appears here and the evaluation record is signed by the listed key. The claim checker requires the record's SHA-256 to be pinned in the claim register and **fails closed**: a non-`NOT_EVALUATED` claim requires successful `gpg --verify` against the registered fingerprint. Missing `gpg`, an invalid signature, or a signature by any other key is a CI failure, never a skip.

**Registry version:** `1.0.1`  
**Date:** 2026-11-28  
**Pinning:** hashed in `tools.lock`.

| Identity | Key ID | Fingerprint | Scope | Status |
| :--- | :--- | :--- | :--- | :--- |
| Independent Auditor <compliance@phasemirror.com> | `0DF0F0CBBCA15DF6` | `9246172DE1FDFB2EBCBDE4360DF0F0CBBCA15DF6` | Claim evaluations and gate-closure tags | active |
| Independent Auditor <auditor@phasemirror.org> | `72F87038689194E2` | `A8773E4FDB4E15A12C95D9B172F87038689194E2` | Claim evaluations and gate-closure tags | active |

Only `active` keys may cast new votes, promote claims, or sign new gate tags. Revoked keys remain registered for historical verification but are excluded from the active quorum. Changes to this table require a new ADR and a synchronized `tools.lock` update.

The gate-closure tag `p2-scaffold-closure` is signed with `0DF0F0CBBCA15DF6`; the bootstrap alias `adr-0008-scope-acceptance` and later `<phase>-closure` tags use the same registered key. CI imports [`governance/reviewer-keys.asc`](governance/reviewer-keys.asc) and runs `scripts/check_gate_tag_chain.py` on every run: each required tag must exist, be annotated, verify against this registered key, and point to an ancestor of HEAD. A force-push or history rewrite breaks that chain. GitHub branch protection is now active on this public repository, so the tag chain is a history-rewrite detector in depth rather than the sole control. Tag names are convention-bound in [`docs/adr/_governance/voting.md`](docs/adr/_governance/voting.md).

GPG web-of-trust status is not an acceptance criterion: a valid signature from a fingerprint pinned in this registry is required, and a trusted-but-unpinned key never counts. This is why a fresh public-only keyring reports `U` and still verifies.

Adding a reviewer requires a new ADR, a `REVIEWERS.md` version bump, a synchronized `tools.lock` update, and import of that reviewer's public key into CI before any claim can be promoted.
