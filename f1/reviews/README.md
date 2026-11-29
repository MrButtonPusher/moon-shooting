# Mathematical adequacy reviews

A kernel-checked theorem answers *“does the proof follow from the stated definitions?”*. An adequacy review answers the different question *“do those definitions encode the intended mathematical object and hypotheses?”*.

ADR-0002 requires an adequacy review before any blueprint intention is promoted to a proved claim. Reviews are plain Markdown records inside this directory. They are evidence artifacts, not ADRs, and must be linked from the claim register.

| Gate | Required review | Scope |
| :--- | :--- | :--- |
| P1 | [`P1-adequacy.md`](P1-adequacy.md) | Arithmetic and toric cube definitions and the equivalence statement. |
| P2 | [`P2-adequacy.md`](P2-adequacy.md) | Face/edge/vertex lattice and foundational cycle operations. |
| Governance | [`VOTE-ADR-0008.md`](VOTE-ADR-0008.md) | Joint registered-reviewer acceptance record for the ADR-0006 scope amendment. |
| Governance | [`VOTE-ADR-0008-bootstrap-addendum.md`](VOTE-ADR-0008-bootstrap-addendum.md) | Joint signed addendum recording the `voting.md` v0-to-v1 bootstrap and hash-locking scope. |
| P1/P2 | [`VOTE-ADR-0004-0005.md`](VOTE-ADR-0004-0005.md) | Joint registered-reviewer acceptance of re-scoped P1 and the P2 scaffold. |
| Canonicalization | [`PUSH-ADR-0004-0005.md`](PUSH-ADR-0004-0005.md) | Dated record of the non-force push that made the signed acceptance commit remote history. |
| Axiom policy | [`VOTE-ADR-0009.md`](VOTE-ADR-0009.md) | Joint registered-reviewer acceptance of the four GAP-1 propext-only theorem names. |
| P3 gaps | [`GAP-1-closure.md`](GAP-1-closure.md) | Signed, hash-bound closure of the lattice-refinement gap; P3 is not entered until all four gaps close. |
| P3 gaps | [`GAP-2-closure.md`](GAP-2-closure.md) | Signed, hash-bound closure of the geometric boundary-decomposition gap; requires GAP-1 and does not enter P3 by itself. |
| P3 gaps | [`GAP-3-closure.md`](GAP-3-closure.md) | Signed, hash-bound statement-only closure of the fan/cone and normal-fan gap; no theorem or attestation. |
| P3 gaps | [`GAP-4-closure.md`](GAP-4-closure.md) | Signed, hash-bound non-goal record for motive semantics; `F1Cycle` stays integer support only. |
| Provenance | [`P3-tree-binding.md`](P3-tree-binding.md) | Signed, hash-bound tree equality, gap evidence citations, claim enumeration, and canonical-repository binding for the squash-merged gap closures. |
| Open question | [`RH-ZMB-obstruction.md`](RH-ZMB-obstruction.md) | Signed, hash-bound exact-rank obstruction: `Q` has rank 2 and inertia `(1,1,1)`, so target signature `(1,2)` is impossible; RH stays `NOT_EVALUATED`. |
| Dependency policy | [`VOTE-ADR-0010.md`](VOTE-ADR-0010.md) | Joint registered-reviewer acceptance of the vendored pinned UOR sources and root CI shim. |

Use [`ADEQUACY_REVIEW_TEMPLATE.md`](ADEQUACY_REVIEW_TEMPLATE.md) for new reviews. A review must name the claim ID, the Lean declarations inspected, the intended object, the hypothesis mapping, any known gap, and an explicit verdict. A missing review keeps its gate open even if the Lean code builds.

ADR acceptance votes use [`_governance/voting.md`](../docs/adr/_governance/voting.md), not the adequacy template. A vote is valid only with signatures from both registered reviewers and a signed acceptance commit.
