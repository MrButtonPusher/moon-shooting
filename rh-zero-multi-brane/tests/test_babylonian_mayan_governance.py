"""Tests for Babylonian & Mayan Cross-Module Governance in rh-zero-multi-brane."""

import math
from typing import Tuple
from src.babylonian_mayan_governance import (
    babylonian_inverse_entropy_gate,
    check_ricci_curvature_tripwire,
    mayan_calendar_round_boundary,
    damped_coupled_regularizer,
    EPS_CURVATURE,
    MAYAN_CALENDAR_ROUND,
)


def test_babylonian_inverse_entropy_damping() -> Tuple[bool, str]:
    alpha_zero = babylonian_inverse_entropy_gate(0.0)
    alpha_one = babylonian_inverse_entropy_gate(1.0)
    alpha_ten = babylonian_inverse_entropy_gate(10.0)

    if alpha_zero != 1.0:
        return False, f"Expected alpha(0.0) == 1.0, got {alpha_zero}"
    if abs(alpha_one - 0.5) > 1e-9:
        return False, f"Expected alpha(1.0) == 0.5, got {alpha_one}"
    if abs(alpha_ten - (1.0 / 11.0)) > 1e-9:
        return False, f"Expected alpha(10.0) == 1/11, got {alpha_ten}"
    return True, "Babylonian inverse-entropy damping gate strictly suppresses spikes as Delta H increases"


def test_ricci_curvature_tripwire() -> Tuple[bool, str]:
    tripped, sigma = check_ricci_curvature_tripwire(0.5 * EPS_CURVATURE)
    if tripped or sigma != 1.0:
        return False, f"Tripwire fired prematurely at {0.5 * EPS_CURVATURE}"

    tripped_div, sigma_zero = check_ricci_curvature_tripwire(2.0 * EPS_CURVATURE)
    if not tripped_div or sigma_zero != 0.0:
        return False, f"Tripwire failed to trip Sigma_i=0 at {2.0 * EPS_CURVATURE}"

    return True, f"Ricci curvature tripwire correctly triggers Sigma_i=0 at eps_curvature={EPS_CURVATURE}"


def test_mayan_calendar_round_modulo() -> Tuple[bool, str]:
    expected_period = math.lcm(260, 365)
    if MAYAN_CALENDAR_ROUND != 18980 or expected_period != 18980:
        return False, f"Calendar round LCM(260, 365) expected 18,980, got {MAYAN_CALENDAR_ROUND}"

    b0 = mayan_calendar_round_boundary(0)
    b_full = mayan_calendar_round_boundary(18980)
    b_next = mayan_calendar_round_boundary(18981)

    if b0 != 0 or b_full != 0 or b_next != 1:
        return False, f"Cyclical boundary failed: b0={b0}, b_full={b_full}, b_next={b_next}"

    return True, "Mayan Calendar Round LCM(260, 365) = 18,980 cyclic homology boundary verified"


def test_damped_coupled_regularizer() -> Tuple[bool, str]:
    res_normal = damped_coupled_regularizer(r_err=1.0, r_bin=1.0, delta_h=0.0, ricci_val=0.0)
    if res_normal["total_regularized_loss"] != 2.0:
        return False, f"Expected loss 2.0, got {res_normal['total_regularized_loss']}"

    res_damped = damped_coupled_regularizer(r_err=1.0, r_bin=1.0, delta_h=1.0, ricci_val=0.0)
    if abs(res_damped["total_regularized_loss"] - 1.0) > 1e-9:
        return False, f"Expected loss 1.0 under delta_h=1.0, got {res_damped['total_regularized_loss']}"

    res_tripped = damped_coupled_regularizer(r_err=1.0, r_bin=1.0, delta_h=0.0, ricci_val=1e-5)
    if res_tripped["total_regularized_loss"] != 0.0 or res_tripped["sovereign_sigma"] != 0.0:
        return False, f"Expected halt (0.0 loss & sigma) upon Ricci tripwire, got {res_tripped}"

    return True, "Damped coupled regularizer dynamically regulates loss and halts on curvature breach"
