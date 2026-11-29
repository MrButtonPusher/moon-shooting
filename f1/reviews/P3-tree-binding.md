Record: P3 gap-closure tree binding
Date: 2026-11-28
Reviewer: Independent Auditor <compliance@phasemirror.com>
Repository: PrimeMateriaCommons/moon-shooting
Canonical commit: 8311e209b3deb4e5bc9615394d9a74fd511e990b
Canonical tree: 58b24b56b0f3f0c81aa87bfe0d7a9e1080813a69
Tag: p3-gaps-closure
Binding: PR 1: signed commit 73f1e1d6aa909a7f9b6efbcabb4568bbe3fe7515 -> merged commit d706fdd4138ead4a1cc6cdda5db22bf00ef53553, tree 37bd94fd6e89f3bf8f5de0e2493d5b0d09aaf753
Binding: PR 2: signed commit e5224a5fbeb19e2add74237c0e0a492c6f0b3ba9 -> merged commit 24d7841584e62a75a042b65a2f0b8630c56c6567, tree 28d02c661317845131633e2fc428c7ef4a3ddd6f
Binding: PR 3: signed commit 93986b153c2435e1776256b5b0315d87f4e5205c -> merged commit 8311e209b3deb4e5bc9615394d9a74fd511e990b, tree 58b24b56b0f3f0c81aa87bfe0d7a9e1080813a69
Evidence: GAP-1 -> reviews/GAP-1-closure.md; theorem UOR.Bridge.F1Cube.Refinement.f1c_face_lattice_refines_square; attestation reports/f1_cube/GAP-1-refinement-verify.json; merged commit d706fdd4138ead4a1cc6cdda5db22bf00ef53553
Evidence: GAP-2 -> reviews/GAP-2-closure.md; theorem UOR.Bridge.F1Cube.Boundary.f1c_boundary_decomposes_into_squares; attestation reports/f1_cube/GAP-2-boundary-verify.json; merged commit 24d7841584e62a75a042b65a2f0b8630c56c6567
Evidence: GAP-3 -> reviews/GAP-3-closure.md; theorem none; attestation none; merged commit 8311e209b3deb4e5bc9615394d9a74fd511e990b
Evidence: GAP-4 -> reviews/GAP-4-closure.md; theorem none; attestation none; merged commit 8311e209b3deb4e5bc9615394d9a74fd511e990b
Claim status: F1C-001=NOT_EVALUATED F1C-002=NOT_EVALUATED F1C-003=NOT_EVALUATED F1C-004=NOT_EVALUATED F1C-005=NOT_EVALUATED F1C-006=NOT_EVALUATED F1C-007=NOT_EVALUATED RH_BRIDGE=NOT_EVALUATED ; authority reports/f1_cube_claim_register.json
Statement: Each PR was squash-merged, so the reviewer-signed branch-tip commit is deliberately not in main ancestry; the governance evidence is exact tree equality between each signed commit and its merged commit, verified by scripts/check_tree_binding.py. The Evidence lines cite the four signed closure records explicitly, including GAP theorem names and attestation paths where applicable: GAP-1 is closed by UOR.Bridge.F1Cube.Refinement.f1c_face_lattice_refines_square with reports/f1_cube/GAP-1-refinement-verify.json at merge d706fdd4138ead4a1cc6cdda5db22bf00ef53553; GAP-2 is closed by UOR.Bridge.F1Cube.Boundary.f1c_boundary_decomposes_into_squares with reports/f1_cube/GAP-2-boundary-verify.json at merge 24d7841584e62a75a042b65a2f0b8630c56c6567; GAP-3 is statement-only and GAP-4 is a non-goal at merge 8311e209b3deb4e5bc9615394d9a74fd511e990b. The checker verifies that each closure record's exact bytes, as pinned by its SHA-256 sidecar, are present in its cited merged tree; GitHub web-flow signatures on merge commits are platform provenance only, not reviewer approval. Repo identity is recorded in docs/adr/_governance/repository-provenance.md. This record closes provenance and evidence citation, not P3 entry; no claim is promoted and F1C-001 through F1C-007 and the RH bridge remain NOT_EVALUATED.
