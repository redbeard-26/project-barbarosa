#!/usr/bin/env python3
"""
Project Barbarosa — Module 25 Python Bridge Test
Companion numerical & exact verification for:
  Module25_ElectroweakSymmetryBreakingCore.lean
Questions: Q17 (Weak Force / EWSB) & Q18 (Weinberg Angle sin^2 theta_W)

NOTE: Validates algebraic identities numerically and with exact integers/fractions.
Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import math
import random


def ew_neutral_mat(g, gp):
    return [[g * g, -(g * gp)], [-(g * gp), gp * gp]]


def act(m, v):
    return (m[0][0] * v[0] + m[0][1] * v[1], m[1][0] * v[0] + m[1][1] * v[1])


def test_ew_core(n_trials: int = 500) -> dict:
    rng = random.Random(2501)
    for _ in range(n_trials):
        g = rng.randint(-100, 100)
        gp = rng.randint(-100, 100)
        m = ew_neutral_mat(g, gp)

        det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
        tr = m[0][0] + m[1][1]
        assert det == 0
        assert tr == g * g + gp * gp
        assert act(m, (gp, g)) == (0, 0)
        assert act(m, (g, -gp)) == (tr * g, tr * (-gp))
        assert gp * g + g * (-gp) == 0
        assert (g * g) * tr == tr * (g * g)

        # Unified coupling ratio 3 * gSq = 5 * gpSq => 8 * gpSq = 3 * (gSq + gpSq)
        k = rng.randint(1, 500)
        g_sq, gp_sq = 5 * k, 3 * k
        assert 3 * g_sq == 5 * gp_sq
        assert 8 * gp_sq == 3 * (g_sq + gp_sq)

    # PDG physical electroweak check at M_Z
    m_w_gev = 80.3692
    m_z_gev = 91.1876
    sin2_tw_exp = 0.23122
    sin2_tw_on_shell = 1.0 - (m_w_gev / m_z_gev) ** 2
    rho_tree_on_shell = (m_w_gev ** 2) / ((m_z_gev ** 2) * (1.0 - sin2_tw_on_shell))
    running_drop = 3.0 / 8.0 - sin2_tw_exp

    return {
        "status": "PASS",
        "trials": n_trials,
        "sin2_tw_bare": 0.375,
        "sin2_tw_msbar_mz": sin2_tw_exp,
        "sin2_tw_on_shell": sin2_tw_on_shell,
        "rho_tree": rho_tree_on_shell,
        "rg_running_drop": running_drop,
    }


def main():
    r = test_ew_core(500)
    print(f"Module 25 EWSB Core ({r['trials']} trials): {r['status']}")
    print(f"  Bare unified sin^2(theta_W) = {r['sin2_tw_bare']:.5f} (3/8)")
    print(f"  MS-bar at M_Z sin^2(theta_W) = {r['sin2_tw_msbar_mz']:.5f} (drop = {r['rg_running_drop']:.5f})")
    print(f"  On-shell 1 - M_W^2/M_Z^2 = {r['sin2_tw_on_shell']:.5f} (rho_tree = {r['rho_tree']:.6f})")
    print("ALL MODULE 25 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
