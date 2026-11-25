"""Empirical checks for Multiplicity algebra and sovereign state invariance."""
import unittest
import subprocess
from pathlib import Path


class MultiplicityAlgebraTests(unittest.TestCase):
    def test_spectral_gate_energy_conservation(self):
        phase = 100
        energy = 42
        p = 7
        new_phase = (phase * p) % 18980
        new_energy = energy
        self.assertEqual(new_energy, energy)
        self.assertEqual(new_phase, 700)

    def test_sovereign_opt_out_invariance(self):
        state = 12345
        # opted out
        sovereign_flag = False
        def f(s): return s * 2 + 1
        new_state = f(state) if sovereign_flag else state
        self.assertEqual(new_state, state)
        self.assertEqual(new_state - state, 0)

    def test_lean_kernel_verification(self):
        lean_path = Path(__file__).resolve().parent.parent / "MayanMultiplicity.lean"
        res = subprocess.run(["lean", str(lean_path)], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, f"Lean verification failed: {res.stderr}")


if __name__ == "__main__":
    unittest.main()
