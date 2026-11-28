# Reviewer key registry

A JSON `evaluation_reviewer` string is self-assertable. A claim may leave `NOT_EVALUATED` only when the reviewer appears here and the evaluation record is signed by the listed key. The claim checker requires the record's SHA-256 to be pinned in the claim register and **fails closed**: a non-`NOT_EVALUATED` claim requires successful `gpg --verify` against the registered fingerprint. Missing `gpg`, an invalid signature, or a signature by any other key is a CI failure, never a skip.

**Registry version:** `1.0.0`  
**Date:** 2026-11-28  
**Pinning:** hashed in `tools.lock`.

| Identity | Key ID | Fingerprint | Scope |
| :--- | :--- | :--- | :--- |
| Independent Auditor <compliance@phasemirror.com> | `0DF0F0CBBCA15DF6` | `9246172DE1FDFB2EBCBDE4360DF0F0CBBCA15DF6` | Claim evaluations and gate-closure tags |
| Independent Auditor <auditor@phasemirror.org> | `72F87038689194E2` | `A8773E4FDB4E15A12C95D9B172F87038689194E2` | Claim evaluations and gate-closure tags |

The gate-closure tag `p2-scaffold-closure` is signed with `0DF0F0CBBCA15DF6`. CI imports [`governance/reviewer-keys.asc`](governance/reviewer-keys.asc) and runs `scripts/check_gate_tag_chain.py` on every run: the tag must exist, be annotated, verify against this registered key, and point to an ancestor of HEAD. A force-push or history rewrite breaks that chain; the tag is the compensating control while GitHub branch protection remains unavailable on this repository plan.

Adding a reviewer requires a new ADR, a `REVIEWERS.md` version bump, a synchronized `tools.lock` update, and import of that reviewer's public key into CI before any claim can be promoted.
