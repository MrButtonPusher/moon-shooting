Gap: GAP-1
Verdict: CLOSED
Date: 2026-11-28
Reviewer: Independent Auditor <compliance@phasemirror.com>
Theorem: UOR.Bridge.F1Cube.Refinement.f1c_face_lattice_refines_square
Attestation: reports/f1_cube/GAP-1-refinement-verify.json
Statement: The cube face lattice is encoded as partial sign assignments ordered by face containment, the square lattice as its two-coordinate analogue, and the refinement map forgets the z coordinate. The proved theorem records that this map is surjective, order-preserving, and rank-non-increasing; it is explicitly not an embedding because vertices differing only in z collapse. The in-face coordinates of the accepted P2 map f1c_faceToSquare agree with the projection, as fixed in docs/adr/_governance/gap-1-design.md. GAP-2 remains open and must state its boundary decomposition on this refined lattice.
