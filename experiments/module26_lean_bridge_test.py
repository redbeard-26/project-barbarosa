#!/usr/bin/env python3
"""
Project Barbarosa — Module 26 Python Bridge Test
Companion numerical & exact verification for:
  Module26_QCDAsymptoticFreedomAndCasimirCore.lean
Questions: Q15 (Strong Force & Color Confinement) & Q16 (Confinement Scale / Lambda_QCD)

NOTE: Validates algebraic identities numerically and with exact `fractions.Fraction`.
Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

from fractions import Fraction
import math
import random


def beta0_scaled3(n_f: int) -> int:
    return 33 - 2 * n_f


def test_qcd_core(n_trials: int = 500) -> dict:
    # Exact SU(3) Casimirs
    n_c = 3
    c_a = Fraction(n_c, 1)
    c_f = Fraction(n_c * n_c - 1, 2 * n_c)
    t_f = Fraction(1, 2)

    assert c_a == Fraction(3, 1)
    assert c_f == Fraction(4, 3)
    assert c_a / c_f == Fraction(9, 4)
    assert n_c * n_c - 1 == 8 == 14 - 6

    # Exact beta_0 = (11/3)*C_A - (4/3)*T_F*N_f
    for n_f in range(0, 30):
        b0 = Fraction(11, 3) * c_a - Fraction(4, 3) * t_f * n_f
        assert 3 * b0 == beta0_scaled3(n_f)
        assert (b0 > 0) == (n_f <= 16)

    assert beta0_scaled3(6) == 21
    assert beta0_scaled3(5) == 23
    assert beta0_scaled3(3) == 27
    assert beta0_scaled3(16) == 1
    assert beta0_scaled3(17) == -1

    # 500 randomized UV-weakening monotonicity checks
    rng = random.Random(2601)
    for _ in range(n_trials):
        n1 = rng.randint(0, 15)
        n2 = rng.randint(n1 + 1, 25)
        assert beta0_scaled3(n2) < beta0_scaled3(n1)

        c = rng.randint(1, 50)
        b0 = rng.randint(1, 33)
        l1 = rng.randint(1, 100)
        l2 = l1 + rng.randint(1, 100)
        assert c * (b0 * l1) < c * (b0 * l2)

    # Physical 1-loop QCD benchmark: alpha_s(M_Z) = 0.1180 (N_f = 5, M_Z = 91.1876 GeV)
    m_z = 91.1876
    alpha_s_mz = 0.1180
    b0_nf5 = 23.0 / 3.0
    lambda_qcd_1loop = m_z * math.exp(-2.0 * math.pi / (b0_nf5 * alpha_s_mz))
    # Running up to 1 TeV
    alpha_s_1tev = 2.0 * math.pi / (b0_nf5 * math.log(1000.0 / lambda_qcd_1loop))
    assert alpha_s_1tev < alpha_s_mz

    return {
        "status": "PASS",
        "trials": n_trials,
        "lambda_qcd_1loop_mev": lambda_qcd_1loop * 1000.0,
        "alpha_s_mz": alpha_s_mz,
        "alpha_s_1tev": alpha_s_1tev,
    }


def main():
    r = test_qcd_core(500)
    print(f"Module 26 QCD Core ({r['trials']} trials): {r['status']}")
    print(f"  N_f=5 1-loop Lambda_QCD(alpha_s(M_Z)=0.1180) = {r['lambda_qcd_1loop_mev']:.1f} MeV")
    print(f"  1-loop running: alpha_s(M_Z) = {r['alpha_s_mz']:.4f} -> alpha_s(1 TeV) = {r['alpha_s_1tev']:.4f}")
    print("ALL MODULE 26 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
