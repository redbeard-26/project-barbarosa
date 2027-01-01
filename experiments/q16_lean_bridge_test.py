#!/usr/bin/env python3
"""
Project Barbarosa — Q16 Companion Python Bridge Test
Validates:
  formal/proposals/2027-01-01/Q16_QCDRunningGap.lean
Extends:
  Module 26 (1-loop β₀, SU(3)_c Casimirs) to 2-loop β₁ and the
  Banks–Zaks conformal window (9 ≤ N_f ≤ 16).

NOTE: Validates exact rational identities (`fractions.Fraction`) and
numerical 2-loop running / fixed-point checks. Does NOT replace a live
Lean 4 kernel check at https://live.lean-lang.org/.
"""

from fractions import Fraction
import math
import random


def beta0_scaled3(n_f: int) -> int:
    return 33 - 2 * n_f


def beta1_scaled3(n_f: int) -> int:
    return 306 - 38 * n_f


def beta1_scaled6(n_f: int) -> int:
    return 612 - 76 * n_f


def bz_num(n_f: int) -> int:
    return beta0_scaled3(n_f)


def bz_den(n_f: int) -> int:
    return -beta1_scaled3(n_f)


def solve_lambda_2loop(mu: float, alpha_s: float, b0: float, b1: float) -> float:
    """
    Standard 2-loop asymptotic relation (exact integration of
    mu d(a)/d(mu) = -2 a^2 (b0 + b1 a), where a = alpha_s / (4*pi)):
      ln(mu^2 / Lambda^2) = 1/(b0*a) + (b1/b0^2) * ln(b0*a / (1 + (b1/b0)*a))
    """
    a = alpha_s / (4.0 * math.pi)
    t = 1.0 / (b0 * a) + (b1 / (b0 * b0)) * math.log((b0 * a) / (1.0 + (b1 / b0) * a))
    return mu * math.exp(-0.5 * t)


def main() -> None:
    # 1. Exact SU(3)_c Casimir check (and general SU(N_c) cross-check)
    n_c = 3
    c_a = Fraction(n_c, 1)
    c_f = Fraction(n_c * n_c - 1, 2 * n_c)
    t_f = Fraction(1, 2)

    assert c_a == Fraction(3, 1)
    assert c_f == Fraction(4, 3)

    for n_f in range(0, 31):
        b0 = Fraction(11, 3) * c_a - Fraction(4, 3) * t_f * n_f
        b1 = (
            Fraction(34, 3) * c_a * c_a
            - Fraction(20, 3) * c_a * t_f * n_f
            - Fraction(4, 1) * c_f * t_f * n_f
        )
        assert 3 * b0 == beta0_scaled3(n_f)
        assert 3 * b1 == beta1_scaled3(n_f)
        assert 6 * b1 == beta1_scaled6(n_f)
        assert beta1_scaled6(n_f) == 2 * beta1_scaled3(n_f)

        # Sign thresholds
        assert (b1 > 0) == (n_f <= 8)
        assert (b1 < 0) == (n_f >= 9)
        assert (b0 > 0 and b1 < 0) == (9 <= n_f <= 16)

    # 2. Exact Standard Model & boundary witnesses
    witnesses = {3: 192, 4: 154, 5: 116, 6: 78, 8: 2, 9: -36, 16: -302, 17: -340}
    for n_f, expected in witnesses.items():
        assert beta1_scaled3(n_f) == expected

    # SM no-BZ-fixed-point check
    for n_f in (3, 4, 5, 6):
        assert beta0_scaled3(n_f) > 0 and beta1_scaled3(n_f) > 0

    # 3. 500 randomized monotonicity checks (mirroring Theorems 9 & 11)
    rng = random.Random(1602)
    n_trials = 500
    for _ in range(n_trials):
        n1 = rng.randint(0, 29)
        n2 = rng.randint(n1 + 1, 30)
        assert beta1_scaled3(n2) < beta1_scaled3(n1)

        bz1 = rng.randint(9, 15)
        bz2 = rng.randint(bz1 + 1, 16)
        assert bz_num(bz2) * bz_den(bz1) < bz_num(bz1) * bz_den(bz2)

    # Endpoint contrast (> 125x)
    assert 125 * (bz_num(16) * bz_den(9)) < bz_num(9) * bz_den(16)

    # 4. Banks-Zaks fixed-point table & honest perturbative validity audit
    print("=== Q16 2-Loop QCD & Banks-Zaks Bridge Test ===")
    print(f"Exact Casimir + Sign Threshold checks (N_f=0..30): PASS")
    print(f"Randomized monotonicity trials: {n_trials}/{n_trials} PASS")
    print("\nBanks-Zaks 2-loop IR fixed point alpha_s* = 4*pi * (-beta_0 / beta_1):")
    nonpert_count = 0
    for n_f in range(9, 17):
        ratio = Fraction(bz_num(n_f), bz_den(n_f))
        alpha_star = 4.0 * math.pi * float(ratio)
        # Honest perturbative flag: 2-loop expansion parameter alpha_s*/pi
        if alpha_star >= 0.75:
            flag = "UNRELIABLE (strong coupling)"
            nonpert_count += 1
        elif alpha_star >= 0.30:
            flag = "MARGINAL"
        else:
            flag = "PERTURBATIVE"
        print(
            f"  N_f={n_f:2d}: 3*b0={bz_num(n_f):2d}, -3*b1={bz_den(n_f):3d}, "
            f"ratio={str(ratio):>6s}, alpha_s*={alpha_star:.4f}  [{flag}]"
        )

    # 5. Physical N_f=5 comparison: 1-loop vs 2-loop Lambda_QCD at alpha_s(M_Z)=0.1180
    m_z = 91.1876  # GeV
    alpha_s_mz = 0.1180
    b0_5 = 23.0 / 3.0
    b1_5 = 116.0 / 3.0
    lam_1 = m_z * math.exp(-2.0 * math.pi / (b0_5 * alpha_s_mz))
    lam_2 = solve_lambda_2loop(m_z, alpha_s_mz, b0_5, b1_5)

    print("\nN_f=5 QCD Scale Benchmark (inputs: M_Z=91.1876 GeV, alpha_s(M_Z)=0.1180):")
    print(f"  1-loop Lambda_QCD^(5) = {lam_1 * 1000.0:.1f} MeV")
    print(f"  2-loop Lambda_QCD^(5) = {lam_2 * 1000.0:.1f} MeV  (shift: {(lam_2 / lam_1 - 1.0) * 100.0:+.1f}%)")
    print("\nHonest Negative / Boundary Results:")
    print(
        f"  - {nonpert_count}/8 flavors inside the 2-loop BZ window (N_f=9..12) have alpha_s* >= 0.75,\n"
        "    so 2-loop perturbation theory breaks down at the lower conformal-window edge."
    )
    print(
        "  - Neither 1-loop nor 2-loop derives alpha_s(M_Z)=0.1180 or Lambda_QCD from Axioms 1-3;\n"
        "    both remain external inputs."
    )
    print("\nOVERALL: PASS (exact algebraic/numerical identities verified; physical gaps remain OPEN)")


if __name__ == "__main__":
    main()
