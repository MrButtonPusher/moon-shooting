/-
F1Cube Phase 1 toric scaffolding (ADR-0004).

Rays from the central lattice point (0,0,0) through the faces, edges, and vertices
of the standard 3-cube in Z^3. This is the combinatorial skeleton named in the
source formulation; it is NOT an equivalence proof and NOT an RH claim.
-/

namespace UOR.Bridge.F1Cube.Toric

/-- Kind of cube stratum hit by a ray. -/
inductive CubeRayKind where
  | face
  | edge
  | vertex
  deriving Repr, DecidableEq

/-- A ray datum: its stratum kind and an integer direction vector. -/
structure CubeRay where
  kind : CubeRayKind
  coords : Int × Int × Int

/-- The finite toric skeleton: face, edge, and vertex rays. -/
structure ToricCube where
  faceRays : List CubeRay
  edgeRays : List CubeRay
  vertexRays : List CubeRay

def f1c_faceRay (a b c : Int) : CubeRay :=
  { kind := CubeRayKind.face, coords := (a, b, c) }

def f1c_edgeRay (a b c : Int) : CubeRay :=
  { kind := CubeRayKind.edge, coords := (a, b, c) }

def f1c_vertexRay (a b c : Int) : CubeRay :=
  { kind := CubeRayKind.vertex, coords := (a, b, c) }

/-- The standard 3-cube ray data: 6 faces, 12 edges, 8 vertices. -/
def f1c_standardCube : ToricCube where
  faceRays := [
    f1c_faceRay 1 0 0, f1c_faceRay (-1) 0 0,
    f1c_faceRay 0 1 0, f1c_faceRay 0 (-1) 0,
    f1c_faceRay 0 0 1, f1c_faceRay 0 0 (-1)]
  edgeRays := [
    f1c_edgeRay 1 1 0, f1c_edgeRay 1 (-1) 0,
    f1c_edgeRay (-1) 1 0, f1c_edgeRay (-1) (-1) 0,
    f1c_edgeRay 1 0 1, f1c_edgeRay 1 0 (-1),
    f1c_edgeRay (-1) 0 1, f1c_edgeRay (-1) 0 (-1),
    f1c_edgeRay 0 1 1, f1c_edgeRay 0 1 (-1),
    f1c_edgeRay 0 (-1) 1, f1c_edgeRay 0 (-1) (-1)]
  vertexRays := [
    f1c_vertexRay 1 1 1, f1c_vertexRay 1 1 (-1),
    f1c_vertexRay 1 (-1) 1, f1c_vertexRay 1 (-1) (-1),
    f1c_vertexRay (-1) 1 1, f1c_vertexRay (-1) 1 (-1),
    f1c_vertexRay (-1) (-1) 1, f1c_vertexRay (-1) (-1) (-1)]

/-- All rays of a toric cube skeleton. -/
def f1c_toric_rays (c : ToricCube) : List CubeRay :=
  c.faceRays ++ c.edgeRays ++ c.vertexRays

/-- Exact combinatorial count for the standard cube. -/
theorem f1c_toric_ray_count : (f1c_toric_rays f1c_standardCube).length = 26 := rfl

end UOR.Bridge.F1Cube.Toric
