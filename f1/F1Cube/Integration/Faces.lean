/-
F1Cube Phase 2 face/edge/vertex scaffolding (ADR-0005).

Explicit face projection into a square-coordinate model, plus an axiom-clean
reference to the existing F1Square honesty status. Boundary decomposition and
lattice refinement remain NOT_EVALUATED: this module supplies the shape and
falsifier-visible data, not a proved geometric theorem.
-/

import F1Square
import F1Cube.Toric

namespace UOR.Bridge.F1Cube.Integration

open UOR.Bridge.F1Cube.Toric

/-- The three coordinate planes of the cube. -/
inductive CubeFaceAxis where
  | xy
  | xz
  | yz
  deriving Repr, DecidableEq

/-- A cube face is a coordinate plane at a fixed ±1 level. -/
structure CubeFace where
  axis : CubeFaceAxis
  fixed : Int

/-- A square-coordinate face point used as the integration target. -/
structure SquareFacePoint where
  axis : CubeFaceAxis
  first : Int
  second : Int

def f1c_faceXY (s : Int) : CubeFace := { axis := CubeFaceAxis.xy, fixed := s }
def f1c_faceXZ (s : Int) : CubeFace := { axis := CubeFaceAxis.xz, fixed := s }
def f1c_faceYZ (s : Int) : CubeFace := { axis := CubeFaceAxis.yz, fixed := s }

/-- The six boundary faces of the standard cube. -/
def f1c_cubeFaces : List CubeFace := [
  f1c_faceXY 1, f1c_faceXY (-1),
  f1c_faceXZ 1, f1c_faceXZ (-1),
  f1c_faceYZ 1, f1c_faceYZ (-1)]

/-- Project a cube face with in-face coordinates to the square model. -/
def f1c_faceToSquare (f : CubeFace) (a b : Int) : SquareFacePoint :=
  { axis := f.axis, first := a, second := b }

/-- Incidence of a toric ray datum with a cube face. -/
def f1c_onFace (v : CubeRay) (f : CubeFace) : Prop :=
  match f.axis with
  | CubeFaceAxis.xy => v.coords.2.2 = f.fixed
  | CubeFaceAxis.xz => v.coords.2.1 = f.fixed
  | CubeFaceAxis.yz => v.coords.1 = f.fixed

/-- Exact six-face count for the standard cube. -/
theorem f1c_boundary_face_count : f1c_cubeFaces.length = 6 := rfl

/-- Face projection preserves its two in-face coordinates by construction. -/
theorem f1c_face_projection_preserves_coordinates (f : CubeFace) (a b : Int) :
    (f1c_faceToSquare f a b).first = a ∧ (f1c_faceToSquare f a b).second = b := by
  constructor <;> rfl

/-- Example falsifier-visible incidence fact: vertex (1,1,1) lies on z = 1. -/
theorem f1c_vertex_on_face_example :
    f1c_onFace (f1c_vertexRay 1 1 1) (f1c_faceXY 1) := rfl

/-- The existing square layer still keeps its RH-bearing crux fields unset. -/
theorem f1c_square_crux_stays_none :
    UOR.Bridge.F1Square.f1SquareStatus.hodgeIndexHolds = none := rfl

end UOR.Bridge.F1Cube.Integration
