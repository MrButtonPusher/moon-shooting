# Repository provenance and canonical identity

**Schema:** `uor/f1-cube-repository-provenance/v1`  
**Applies to:** canonical `main` for F₁Cube governance evidence  
**Enforced by:** [`scripts/check_tree_binding.py`](../../../scripts/check_tree_binding.py), [`branch-protection.md`](branch-protection.md)

**Canonical repository is now `PrimeMateriaCommons/moon-shooting`; prior tags, ADRs, and locks were carried forward into this history at commit `2aea3944ca8f284bd3488dd7c668480f8395286b` and the canonical path was recorded in `branch-protection.md` at signed commit `73f1e1d6aa909a7f9b6efbcabb4568bbe3fe7515`, merged as `d706fdd4138ead4a1cc6cdda5db22bf00ef53553`.**

The one-line record above is the governance statement. The rest of this note fixes link policy so no report has to infer provenance from a PR URL.

## Identity chain

- Upstream source project: `UOR-Foundation/f1`. Its content and the pre-existing signed tags were inherited by this research program.
- Intermediate GitHub name: `MrButtonPusher/moon-shooting`, which GitHub redirects to the current name.
- Canonical name for this governance record: `PrimeMateriaCommons/moon-shooting`. The repository transfer occurred before the GAP merges; `branch-protection.md` records the verified settings at this path.
- The monorepo initialization commit `2aea3944ca8f284bd3488dd7c668480f8395286b` is the carry-forward point for the prior tags, ADRs, and lock files into the current history. `p2-scaffold-closure`, `adr-0008-scope-acceptance`, and `p1-p2-closure` all point to descendants of that commit. Those three signed tags and every accepted ADR body hash in `docs/adr/_governance/accepted_hashes.json` carried forward intact; `check_gate_tag_chain.py` and `check_adr_log.py` verify them on the canonical repository. `p3-gaps-closure` was created afterward from a registered reviewer key on the gap-closure merge, not at migration time.

## Link policy

- F₁Cube gap evidence, merge commits, signed closure records, and the new `p3-gaps-closure` tag are cited only at `https://github.com/PrimeMateriaCommons/moon-shooting`.
- `README.md` CI badge and `MAINTAINERS.md` now name the canonical repository. Historical upstream references in `MAINTAINERS.md` are explicitly labelled as evidence-date context.
- `docs/F1 Cube Formulation.txt` is immutable by governance. Its `UOR-Foundation/f1` references are historical source-formulation context and are deliberately not edited; they do not relocate canonical `main`.
- `rh-zero-multi-brane/` documents describe a downstream RFC to the upstream project. They are outside F₁ production and are not canonical evidence for these gaps.

## Why this matters for closure

A PR URL is provenance, not a signature. Canonical evidence is the signed record plus its SHA-256 sidecar, the registered reviewer signatures, the signed gate tag, and the tree binding in [`reviews/P3-tree-binding.md`](../../../reviews/P3-tree-binding.md). Repository identity is therefore recorded here rather than inferred from merge-commit metadata.
