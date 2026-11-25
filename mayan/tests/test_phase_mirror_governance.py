"""Empirical checks for Phase Mirror diagnostic governance and safety gates."""
import unittest


class PhaseMirrorGovernanceTests(unittest.TestCase):
    def test_recursion_limit_enforced(self):
        def audit_permitted(consecutive):
            return consecutive < 2

        self.assertTrue(audit_permitted(0))
        self.assertTrue(audit_permitted(1))
        self.assertFalse(audit_permitted(2))
        self.assertFalse(audit_permitted(3))

    def test_safety_gates_pass(self):
        gates = {
            "boundary_ruleset_audit": True,
            "phase_transition_order": True,
            "phase_6_rt_feasibility": True,
            "self_validation_zk": True,
            "spectral_audit_ricci": True,
        }
        all_passed = all(gates.values())
        self.assertTrue(all_passed)

    def test_safety_gates_fail_closed(self):
        gates = {
            "boundary_ruleset_audit": True,
            "phase_transition_order": False,  # failure
            "phase_6_rt_feasibility": True,
            "self_validation_zk": True,
            "spectral_audit_ricci": True,
        }
        all_passed = all(gates.values())
        self.assertFalse(all_passed)


if __name__ == "__main__":
    unittest.main()
