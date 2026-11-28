# Mathematical adequacy reviews

A kernel-checked theorem answers *“does the proof follow from the stated definitions?”*. An adequacy review answers the different question *“do those definitions encode the intended mathematical object and hypotheses?”*.

ADR-0002 requires an adequacy review before any blueprint intention is promoted to a proved claim. Reviews are plain Markdown records inside this directory. They are evidence artifacts, not ADRs, and must be linked from the claim register.

| Gate | Required review | Scope |
| :--- | :--- | :--- |
| P1 | [`P1-adequacy.md`](P1-adequacy.md) | Arithmetic and toric cube definitions and the equivalence statement. |
| P2 | [`P2-adequacy.md`](P2-adequacy.md) | Face/edge/vertex lattice and foundational cycle operations. |

Use [`ADEQUACY_REVIEW_TEMPLATE.md`](ADEQUACY_REVIEW_TEMPLATE.md) for new reviews. A review must name the claim ID, the Lean declarations inspected, the intended object, the hypothesis mapping, any known gap, and an explicit verdict. A missing review keeps its gate open even if the Lean code builds.
