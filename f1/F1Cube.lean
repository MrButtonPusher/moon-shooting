-- F1Cube — Phase 1 scaffolding root module.
--
-- Builds the arithmetic, toric, and equivalence-interface modules under the same
-- pinned kernel and UOR library as F1Square. The equivalence is stated as a
-- proposition and interface; no witness is asserted. See ADR-0004.

import F1Cube.Smoke
import F1Cube.Arithmetic
import F1Cube.Toric
import F1Cube.Equivalence
import F1Cube.Integration
import F1Cube.Cycles
import F1Cube.P3.Refinement
import F1Cube.P3.Boundary
