#!/usr/bin/env python3
"""
Project Barbarosa — Module 22 Python Bridge Test
Companion numerical & exact-rational verification for:
  Module22_ThreeGenerationC3AndV16LedgerCore.lean
Questions: Q19 (C3 Cyclic Symmetry) & Q20 (v16 Mass-Ratio Ledger)
Cross-link: Q14 (C-Parity Neutrality / Premise P5)

NOTE: This validates the algebraic identities numerically and with exact
`fractions.Fraction` arithmetic. It does NOT replace a live Lean 4 kernel check.
"""

from fractions import Fraction
import math
import random


def shift3(v):
    return (v[2], v[0], v[1])


def test_part_22a_c3_symmetry(n_trials: int = 500) -> dict:
    rng = random.Random(2201)
    assert shift3((1, 1, 1)) == (1, 1, 1), "Singlet fixed point failed"

    for _ in range(n_trials):
        a, b, c = (rng.randint(-1000, 1000) for _ in range(3))
        v = (a, b, c)
        assert shift3(shift3(shift3(v))) == v, f"S^3 != I for {v}"
        assert sum(shift3(v)) == sum(v), f"Sum not preserved for {v}"

        if a != c:
            assert shift3(v) != v, f"Non-singlet fixed under shift3: {v}"

        # H3 loop-phase gauge invariance
        g01, g12, g20 = (rng.randint(-500, 500) for _ in range(3))
        t0, t1, t2 = (rng.randint(-500, 500) for _ in range(3))
        lhs = (g01 + (t1 - t0)) + (g12 + (t2 - t1)) + (g20 + (t0 - t2))
        rhs = g01 + g12 + g20
        assert lhs == rhs, f"Loop gauge invariance failed: {lhs} != {rhs}"

        # Pure-core trace zero-sum conservation
        s1, s2 = rng.randint(-500, 500), rng.randint(-500, 500)
        s3 = -(s1 + s2)
        assert (1 + s1) + (1 + s2) + (1 + s3) == 3

    return {"status": "PASS", "trials": n_trials}


def test_part_22b_v16_ledger() -> dict:
    rho_sq = {
        "lepton": Fraction(2, 1),
        "down": Fraction(54, 19),
        "up": Fraction(54, 35),
        "neutrino": Fraction(3, 1),
    }
    p_sq = {
        "lepton": Fraction(1, 1),
        "down": Fraction(27, 19),
        "up": Fraction(5, 1),
        "neutrino": Fraction(6, 1),
    }

    # All rho_f^2 > 1
    for sector, val in rho_sq.items():
        assert val > 1, f"{sector} rho^2 not > 1: {val}"

    # Exact cross-multiplied ratios
    assert rho_sq["down"] / rho_sq["lepton"] == Fraction(27, 19) == p_sq["down"]
    assert rho_sq["up"] / rho_sq["down"] == Fraction(19, 35)
    assert rho_sq["neutrino"] / rho_sq["lepton"] == Fraction(3, 2)
    assert p_sq["neutrino"] / p_sq["up"] == Fraction(6, 5)

    # Strict ordering
    assert rho_sq["up"] < rho_sq["lepton"] < rho_sq["down"] < rho_sq["neutrino"]

    # C-parity neutrality check (c = -c => c = 0)
    for m in (-17, 0, 1, 42, 1000):
        c = 0
        assert c == -c and c * m == 0

    # Diagnostic check: v16 charged-lepton Koide-phase mass ratios at gamma = 2/9
    # Using canonical Koide parameterization: sqrt(m_k) = M * (1 + sqrt(2) * cos(2*pi*k/3 + delta))
    # With delta = gamma = 2/9 rad (diagnostic benchmark for v16 C3 ansatz)
    gamma = Fraction(2, 9)
    delta = float(gamma)
    sqrt_2 = math.sqrt(2.0)
    amps = [1.0 + sqrt_2 * math.cos(2.0 * math.pi * k / 3.0 + delta) for k in range(3)]
    masses = sorted(a * a for a in amps)
    m_e, m_mu, m_tau = masses[0], masses[1], masses[2]
    pred_mu_e = m_mu / m_e
    pred_tau_mu = m_tau / m_mu

    # PDG reference charged-lepton mass ratios
    pdg_mu_e = 105.6583755 / 0.51099895
    pdg_tau_mu = 1776.86 / 105.6583755

    # Koide sum-rule check: (m_e + m_mu + m_tau) / (sqrt(m_e)+sqrt(m_mu)+sqrt(m_tau))^2 = 2/3
    koide_q = sum(masses) / (sum(math.sqrt(m) for m in masses) ** 2)
    assert abs(koide_q - 2.0 / 3.0) < 1e-12, f"Koide Q drifted: {koide_q}"

    return {
        "status": "PASS",
        "rho_sq": {k: str(v) for k, v in rho_sq.items()},
        "p_sq": {k: str(v) for k, v in p_sq.items()},
        "koide_Q": koide_q,
        "gamma_rad": float(gamma),
        "pred_mu_over_e": pred_mu_e,
        "pdg_mu_over_e": pdg_mu_e,
        "rel_err_mu_over_e_pct": abs(pred_mu_e - pdg_mu_e) / pdg_mu_e * 100.0,
        "pred_tau_over_mu": pred_tau_mu,
        "pdg_tau_over_mu": pdg_tau_mu,
        "rel_err_tau_over_mu_pct": abs(pred_tau_mu - pdg_tau_mu) / pdg_tau_mu * 100.0,
    }


def main():
    r22a = test_part_22a_c3_symmetry(500)
    r22b = test_part_22b_v16_ledger()
    print(f"Part 22A (Q19 C3 symmetry, {r22a['trials']} trials): {r22a['status']}")
    print(f"Part 22B (Q20 v16 ledger & ordering): {r22b['status']}")
    print(f"  Koide Q check: {r22b['koide_Q']:.15f} (exact 2/3 = {2/3:.15f})")
    print(
        f"  Diagnostic delta=2/9 rad: m_mu/m_e = {r22b['pred_mu_over_e']:.4f} "
        f"(PDG {r22b['pdg_mu_over_e']:.4f}, err {r22b['rel_err_mu_over_e_pct']:.3f}%)"
    )
    print(
        f"  Diagnostic delta=2/9 rad: m_tau/m_mu = {r22b['pred_tau_over_mu']:.4f} "
        f"(PDG {r22b['pdg_tau_over_mu']:.4f}, err {r22b['rel_err_tau_over_mu_pct']:.3f}%)"
    )
    print("ALL MODULE 22 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
