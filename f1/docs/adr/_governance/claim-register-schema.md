# Claim register schema — non-promoting evidence

**Schema:** `uor/f1-cube-claim-register/v2`  
**Enforced by:** `docs/adr/_governance/check_adr_log.py`

A passing test is evidence that a check ran. It is **not** a review, and it never promotes a claim. The register therefore separates evidence pointers from evaluation state.

## Per-claim fields

| Field | Meaning |
| :--- | :--- |
| `status` | Canonical claim state (`NOT_EVALUATED`, `OPEN`, `TESTED`, `PROVED`, `RETRACTED`). |
| `evaluation_status` | Authoritative evaluation state. Must equal `status`; drift is a checker error. |
| `evidence_links` | Typed pointers to tests, attestations, formal modules, and reviews. Every entry has `kind`, `path`, and `promotes_claim: false`. |
| `evaluation_reviewer` | `null` until evaluated; otherwise an identity listed in [`REVIEWERS.md`](../../REVIEWERS.md). |
| `reviewer_key_id` | `null` until evaluated; otherwise the GPG key ID listed for that reviewer. |
| `evaluation_record` | `null` until evaluated; otherwise a dated review file containing `Reviewer:` and a `YYYY-MM-DD` date. |
| `evaluation_record_sha256` | `null` until evaluated; otherwise SHA-256 of the signed evaluation record file. |
| `evaluation_record_signature` | `null` until evaluated; otherwise an existing detached `.asc` signature over the record. |
| `gap_closure` | `null` until a named gap-closure record exists. For `F1C-004` and `F1C-005`, required before any non-`NOT_EVALUATED` status. |
| `tests`, `attestation`, `falsifiers`, `basis`, `adr`, `formal_module` | Existing required fields retained for backward compatibility. |

## Evaluation rule

1. Every claim starts with `evaluation_status: NOT_EVALUATED` and all evaluation/signature fields `null`.
2. Every `evidence_links` entry must have `promotes_claim: false`. Evidence cannot self-promote.
3. A claim may leave `NOT_EVALUATED` only when all of the following exist:
   - a non-empty `evaluation_reviewer` listed in `REVIEWERS.md`, with a matching `reviewer_key_id`;
   - an `evaluation_record` file containing a reviewer line and a dated `YYYY-MM-DD` value;
   - a detached `evaluation_record_signature` whose SHA-256-bound record matches `evaluation_record_sha256`, successfully verified by `gpg --verify` against the reviewer's registered fingerprint. `gpg` absence, invalid signatures, and signatures from unregistered keys are CI failures; verification never degrades to a skip.
4. `F1C-004` and `F1C-005` cannot be promoted by evidence or a reviewer alone. They additionally require a named `gap_closure` record that names `GAP-1` through `GAP-4` and carries a reviewer/date. This implements ADR-0005's P3 entry conditions.
5. `F1C-007` (RH bridge) is permanently locked at `NOT_EVALUATED` and may not carry an attestation, evidence links, or an evaluation record.
6. Finite or metamorphic tests never establish a universal claim. They are typed as evidence pointers only.

Use `reviews/ADEQUACY_REVIEW_TEMPLATE.md` as the evaluation record template. Reviewers must be registered in [`REVIEWERS.md`](../../REVIEWERS.md); a bare JSON name is not sufficient.
