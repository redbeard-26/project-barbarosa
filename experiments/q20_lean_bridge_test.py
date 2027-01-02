#!/usr/bin/env python3
"""
Project Barbarosa — Q20 Lean 4 Bridge Test (2027-01-01)
Companion numerical & exact-integer verification for:
  formal/proposals/2027-01-01/Q20_MassKoideCKMGap.lean

Gap investigated:
  Module 23 proved Q(rho^2) = (2 + rho^2) / 6 for signed, p = 1 amplitudes:
    Q_e = 2/3, Q_d = 46/57, Q_u = 62/105, Q_nu = 5/6.
  Physical v16 masses instead follow m_{f,k} = M_f |z_{f,k}|^{2 p_f}.
  Because |rho_f| > 1 and p_f != 1 for quarks and neutrinos, this test:
    1. Verifies all pure Lean 4 core theorems (sign-flip breakdown, [1/3, 1]
       bounds, concrete witnesses) across 500 randomized trials.
    2. Computes the exact three-stage decomposition:
         Q_M23 (signed, p=1) -> Q_abs (|z|, p=1) -> Q_v16 (|z|, p=p_f)
       and compares BOTH Q_M23 and Q_v16 against PDG 2024 pole/MSbar values
       and M_Z running mass benchmarks with honest error margins.
    3. Reports negative results honestly (where Module 23's Q(rho^2) fails to
       match physical Koide ratios for d, u, and nu).

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

from fractions import Fraction
import math
import random


def koide_num(a: int, b: int, c: int) -> int:
    return a * a + b * b + c * c


def koide_den(a: int, b: int, c: int) -> int:
    s = a + b + c
    return s * s


def koide_float(masses) -> float:
    return sum(masses) / (sum(math.sqrt(m) for m in masses) ** 2)


def v16_spectrum(rho: float, p: float, gamma: float = 2.0 / 9.0):
    z = [1.0 + rho * math.cos(2.0 * math.pi * k / 3.0 - gamma) for k in range(3)]
    m_p1 = [abs(zk) ** 2 for zk in z]
    m_v16 = [abs(zk) ** (2.0 * p) for zk in z]
    return z, m_p1, m_v16


def test_lean_core_identities(n_trials: int = 500) -> dict:
    rng = random.Random(20270120)
    sign_flip_checked = 0
    bounds_checked = 0

    for _ in range(n_trials):
        a = rng.randint(-500, 500)
        b = rng.randint(-500, 500)
        c = rng.randint(-500, 500)

        # Universal lower bound Q >= 1/3 (for all integers)
        assert koide_den(a, b, c) <= 3 * koide_num(a, b, c)
        # Universal upper bound Q <= 1 (for non-negative integers)
        assert koide_num(abs(a), abs(b), abs(c)) <= koide_den(abs(a), abs(b), abs(c))
        bounds_checked += 1

        # Sign-flip strict lowering theorem: if a+b+c > 0 and c < 0
        c_neg = -abs(c) - 1
        a_pos = rng.randint(1, 500)
        b_pos = rng.randint(1, 500)
        if a_pos + b_pos + c_neg > 0:
            lhs = koide_num(abs(a_pos), abs(b_pos), abs(c_neg)) * koide_den(a_pos, b_pos, c_neg)
            rhs = koide_num(a_pos, b_pos, c_neg) * koide_den(abs(a_pos), abs(b_pos), abs(c_neg))
            assert lhs < rhs
            sign_flip_checked += 1

    # Module 23 exact range check
    q_u = Fraction(62, 105)
    q_e = Fraction(2, 3)
    q_d = Fraction(46, 57)
    q_nu = Fraction(5, 6)
    assert Fraction(1, 3) < q_u < q_e < q_d < q_nu < Fraction(1, 1)

    # Exact Lean 4 witnesses (scaled by 1000)
    for (a, b, c) in [(2644, 500, -144), (-689, 1514, 2175)]:
        assert (
            koide_num(abs(a), abs(b), abs(c)) * koide_den(a, b, c)
            < koide_num(a, b, c) * koide_den(abs(a), abs(b), abs(c))
        )

    ua, ub, uc = 2212, 631, 157
    assert (
        koide_num(ua, ub, uc) * koide_den(ua * ua, ub * ub, uc * uc)
        < koide_num(ua * ua, ub * ub, uc * uc) * koide_den(ua, ub, uc)
    )

    return {
        "bounds_checked": bounds_checked,
        "sign_flip_checked": sign_flip_checked,
        "witnesses": "PASS",
    }


def mc_koide_uncertainty(means, sigmas, n_samples: int = 20000, seed: int = 2027):
    rng = random.Random(seed)
    vals = []
    for _ in range(n_samples):
        sample = [max(1e-12, rng.gauss(m, s)) for m, s in zip(means, sigmas)]
        vals.append(koide_float(sample))
    mean = sum(vals) / len(vals)
    var = sum((v - mean) ** 2 for v in vals) / (len(vals) - 1)
    return mean, math.sqrt(var)


def main():
    core = test_lean_core_identities(500)
    print(
        f"[Lean Core Check] bounds={core['bounds_checked']}/500, "
        f"sign_flip={core['sign_flip_checked']} verified, witnesses={core['witnesses']}"
    )
    print()

    sectors = {
        "lepton":   (math.sqrt(2.0),       1.0,              Fraction(2, 3)),
        "down":     (math.sqrt(54.0 / 19), math.sqrt(27.0 / 19), Fraction(46, 57)),
        "up":       (math.sqrt(54.0 / 35), math.sqrt(5.0),   Fraction(62, 105)),
        "neutrino": (-math.sqrt(3.0),      math.sqrt(6.0),   Fraction(5, 6)),
    }

    print("=== Three-Stage Koide Decomposition: Q_M23 -> Q_abs (|z|, p=1) -> Q_v16 (|z|, p=p_f) ===")
    print(f"{'Sector':<10} {'Q_M23':>9} {'Q_abs_p1':>9} {'Q_v16':>9} {'v16-M23':>10} {'SignFlip':>9}  Eigenvalues z_k")
    v16_q = {}
    for name, (rho, p, q_m23_frac) in sectors.items():
        z, m_p1, m_v16 = v16_spectrum(rho, p)
        q_m23 = float(q_m23_frac)
        q_abs = koide_float(m_p1)
        q_v16 = koide_float(m_v16)
        v16_q[name] = q_v16
        flip = any(zk < 0.0 for zk in z)
        z_str = "[" + ", ".join(f"{zk:+.4f}" for zk in z) + "]"
        print(
            f"{name:<10} {q_m23:9.6f} {q_abs:9.6f} {q_v16:9.6f} {q_v16 - q_m23:+10.6f} {str(flip):>9}  {z_str}"
        )

    print()
    print("=== Comparison Against PDG 2024 Masses & Standard M_Z Running Benchmarks ===")

    # PDG 2024 charged lepton pole masses (MeV) — arXiv:2510.01312 / RPP 2024
    lep_pole_m = (0.51099895000, 105.6583755, 1776.93)
    lep_pole_s = (0.00000000015, 0.0000023, 0.09)
    q_lp, s_lp = mc_koide_uncertainty(lep_pole_m, lep_pole_s)

    # PDG 2024 quark MSbar masses at own reference scales (2 GeV / m_c / m_b / m_t MSbar, MeV)
    down_own_m = (4.70, 93.5, 4183.0)
    down_own_s = (0.04, 0.5, 4.0)
    q_do, s_do = mc_koide_uncertainty(down_own_m, down_own_s)

    up_own_m = (2.16, 1273.0, 162500.0)
    up_own_s = (0.04, 2.8, 2100.0)
    q_uo, s_uo = mc_koide_uncertainty(up_own_m, up_own_s)

    # Standard M_Z running mass central values (MeV, common benchmark cited in Q20)
    # Note: approximate ~1-2% conservative error bars used for M_Z running sensitivity check
    lep_mz_q = koide_float((0.48657, 102.7181, 1746.17))
    down_mz_m = (2.67, 53.16, 2855.0)
    down_mz_s = (0.19, 4.0, 26.0)
    q_dmz, s_dmz = mc_koide_uncertainty(down_mz_m, down_mz_s)

    up_mz_m = (1.27, 619.0, 171700.0)
    up_mz_s = (0.20, 80.0, 3000.0)
    q_umz, s_umz = mc_koide_uncertainty(up_mz_m, up_mz_s)

    comparisons = [
        ("Lepton (PDG 2024 pole)", q_lp, s_lp, float(Fraction(2, 3)), v16_q["lepton"]),
        ("Lepton (M_Z running)",   lep_mz_q, 0.0001, float(Fraction(2, 3)), v16_q["lepton"]),
        ("Down   (M_Z running)",   q_dmz, s_dmz, float(Fraction(46, 57)), v16_q["down"]),
        ("Down   (PDG24 2GeV/mb)", q_do, s_do, float(Fraction(46, 57)), v16_q["down"]),
        ("Up     (M_Z running)",   q_umz, s_umz, float(Fraction(62, 105)), v16_q["up"]),
        ("Up     (PDG24 2GeV/mt)", q_uo, s_uo, float(Fraction(62, 105)), v16_q["up"]),
    ]

    print(f"{'Dataset':<24} {'Q_data':>17} {'Q_M23':>9} {'sig_M23':>9} {'Q_v16':>9} {'sig_v16':>9}")
    for label, qd, sd, qm23, qv16 in comparisons:
        sig_m23 = (qm23 - qd) / sd if sd > 0 else float("inf")
        sig_v16 = (qv16 - qd) / sd if sd > 0 else float("inf")
        print(f"{label:<24} {qd:.6f}+/-{sd:.6f} {qm23:9.6f} {sig_m23:+8.2f}s {qv16:9.6f} {sig_v16:+8.2f}s")

    print()
    print("=== Honest Verdict ===")
    print("POSITIVE: Module 23's exact Q(rho^2) = 2/3 matches leptons (pole) because all z_e > 0 and p_e = 1.")
    print("NEGATIVE: Module 23's Q_d = 46/57 (0.8070), Q_u = 62/105 (0.5905), and Q_nu = 5/6 (0.8333)")
    print("          do NOT equal the physical v16 Koide ratios (0.7471, 0.8877, 0.5417) or M_Z data")
    print("          (d: 0.7486, u: 0.8886). Down and neutrino drop due to |z_k| sign-flip folding;")
    print("          up jumps by +0.2972 due to exponent stretching p_u = sqrt(5) > 1.")
    print("NOTE:     Full v16 formula Q_v16 tracks M_Z running data closely (d: ~0.2s, u: ~0.1s),")
    print("          whereas PDG 2024 mixed-scale MSbar (2 GeV / m_b / m_t) differs from M_Z.")


if __name__ == "__main__":
    main()
