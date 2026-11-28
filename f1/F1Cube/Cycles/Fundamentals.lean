/-
F1Cube Phase 2 cycle foundations (ADR-0005).

Foundational cycle data and basic operations only. Nothing here is derived from
the RH conclusion, the Hodge crux, or the equivalence statement; no smuggling.
-/

namespace UOR.Bridge.F1Cube.Cycles

/-- A cycle is scaffolding support data indexed by cube directions. -/
structure F1Cycle where
  support : List (Int × Int × Int)

/-- The empty cycle. -/
def f1c_cycleEmpty : F1Cycle := ⟨[]⟩

/-- Basic cycle combination by support union (append, with multiplicity). -/
def f1c_cycleAppend (a b : F1Cycle) : F1Cycle := ⟨a.support ++ b.support⟩

/-- Cycle combination is associative. -/
theorem f1c_cycleAppend_assoc (a b c : F1Cycle) :
    f1c_cycleAppend (f1c_cycleAppend a b) c =
      f1c_cycleAppend a (f1c_cycleAppend b c) := by
  cases a
  cases b
  cases c
  simp [f1c_cycleAppend]

/-- Empty cycle is a left identity. -/
theorem f1c_cycleEmpty_left (a : F1Cycle) : f1c_cycleAppend f1c_cycleEmpty a = a := by
  cases a
  simp [f1c_cycleAppend, f1c_cycleEmpty]

/-- Empty cycle is a right identity. -/
theorem f1c_cycleEmpty_right (a : F1Cycle) : f1c_cycleAppend a f1c_cycleEmpty = a := by
  cases a
  simp [f1c_cycleAppend, f1c_cycleEmpty]

end UOR.Bridge.F1Cube.Cycles
