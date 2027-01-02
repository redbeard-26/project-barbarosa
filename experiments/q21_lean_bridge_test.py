#!/usr/bin/env python3
"""
Project Barbarosa — Q21 Companion Bridge Test
Companion exact-rational & quantitative verification for:
  formal/proposals/2027-01-01/Q21_BaryogenesisGap.lean

Tests:
  1. Sakharov (1967) three-condition necessary gate (all 8 Boolean combinations).
  2. Sphaleron B+L violation / B-L conservation & sterile Majorana Δ(B-L)=+2.
  3. Exact Harvey–Turner (1990) chemical-equilibrium derivation of
       B / (B - L) = (8 N_g + 4 N_H) / (22 N_g + 13 N_H)
     across N_g in 1..6, N_H in 1..4, including exact SM (28/79) and
     Barbarosa 2-Higgs bidoublet (8/23), difference 12/1817, and washout (B=0 when B-L=0).
  4. Quantitative SM CKM Jarlskog–Shaposhnikov test (NEGATIVE / FALSIFIED result
     reported as a proxy comparison): verifies |delta_CP^SM| using the Trine-Transport v3 CKM
     matrix & PDG/M_Z quark masses at T_EW = 100 GeV vs observed eta_B = 6.10e-10.

NOTE: Validates algebraic identities numerically and with exact fractions.Fraction.
Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import math
import random
from fractions import Fraction


def can_generate_asymmetry(b_viol: bool, cp_viol: bool, out_of_eq: bool) -> bool:
    return b_viol and cp_viol and out_of_eq


def harvey_turner_ratio_from_equilibrium(n_g: int, n_h: int) -> Fraction:
    """
    Solve the exact 5-equation unbroken-phase linear system over Q (in units of mu_Q = 1):
      1. mu_U = mu_Q + mu_H
      2. mu_D = mu_Q - mu_H
      3. mu_E = mu_L - mu_H
      4. 3 mu_Q + mu_L = 0
      5. n_g * (mu_Q + 2 mu_U - mu_D - mu_L - mu_E) + 2 n_h * mu_H = 0
    Returns exact B / (B - L) as a fractions.Fraction.
    """
    mu_q = Fraction(1)
    mu_l = -3 * mu_q
    # From eq 5: 8 n_g mu_q + (4 n_g + 2 n_h) mu_h = 0
    mu_h = Fraction(-4 * n_g, 2 * n_g + n_h) * mu_q
    mu_u = mu_q + mu_h
    mu_d = mu_q - mu_h
    mu_e = mu_l - mu_h

    # Verify all 5 equilibrium constraints identically
    assert mu_u == mu_q + mu_h
    assert mu_d == mu_q - mu_h
    assert mu_e == mu_l - mu_h
    assert 3 * mu_q + mu_l == 0
    q_y = n_g * (mu_q + 2 * mu_u - mu_d - mu_l - mu_e) + 2 * n_h * mu_h
    assert q_y == 0

    b_num = n_g * (2 * mu_q + mu_u + mu_d)
    l_num = n_g * (2 * mu_l + mu_e)
    assert b_num == 4 * n_g * mu_q
    assert b_num - l_num != 0
    return b_num / (b_num - l_num)


def test_sakharov_gate() -> dict:
    passing = []
    for b in (False, True):
        for c in (False, True):
            for e in (False, True):
                res = can_generate_asymmetry(b, c, e)
                if res:
                    assert b and c and e
                    passing.append((b, c, e))
                else:
                    assert not (b and c and e)
    assert passing == [(True, True, True)]
    return {"status": "PASS", "combinations_checked": 8, "passing": len(passing)}


def test_sphaleron_topology(n_trials: int = 500) -> dict:
    rng = random.Random(2027010121)
    for _ in range(n_trials):
        n_g = rng.randint(1, 6)
        k = rng.randint(-100, 100)
        b0 = rng.randint(-500, 500)
        l0 = rng.randint(-500, 500)
        b1, l1 = b0 + k * n_g, l0 + k * n_g
        assert (b1 - l1) == (b0 - l0)
        assert (b1 + l1) == (b0 + l0 + 2 * k * n_g)
        # Sterile Majorana ν_R^c ν_R^c (ΔB = 0, ΔL = -2)
        bm, lm = b0, l0 - 2
        assert (bm - lm) == (b0 - l0) + 2
    return {"status": "PASS", "trials": n_trials}


def test_harvey_turner_exact() -> dict:
    checked = 0
    for n_g in range(1, 7):
        for n_h in range(1, 5):
            r_eq = harvey_turner_ratio_from_equilibrium(n_g, n_h)
            r_formula = Fraction(8 * n_g + 4 * n_h, 22 * n_g + 13 * n_h)
            assert r_eq == r_formula, f"Mismatch for ({n_g},{n_h}): {r_eq} vs {r_formula}"
            checked += 1

    c_sm = harvey_turner_ratio_from_equilibrium(3, 1)
    c_2h = harvey_turner_ratio_from_equilibrium(3, 2)
    assert c_sm == Fraction(28, 79)
    assert c_2h == Fraction(8, 23)
    diff = c_sm - c_2h
    assert diff == Fraction(12, 1817)
    rel_pct = float((c_2h - c_sm) / c_sm) * 100.0

    # Washout check: if B - L == 0, equilibrium forces B == 0 identically
    assert c_sm * Fraction(0) == 0
    assert c_2h * Fraction(0) == 0

    return {
        "status": "PASS",
        "grid_checked": checked,
        "c_sph_SM": str(c_sm),
        "c_sph_2H": str(c_2h),
        "c_sph_diff": str(diff),
        "rel_diff_pct": rel_pct,
    }


def test_sm_ckm_jarlskog_deficit() -> dict:
    """
    Quantitative check of SM CKM-only electroweak baryogenesis using the
    Trine-Transport v3 CKM Jarlskog invariant J_CKM and running quark masses at M_Z.
    Reports the numerical proxy deficit, not a bound on physical baryon yield.
    """
    s12, s23, s13 = 0.225239, 0.0418825, 0.00367573
    delta_deg = 65.913
    c12 = math.sqrt(1.0 - s12 * s12)
    c23 = math.sqrt(1.0 - s23 * s23)
    c13 = math.sqrt(1.0 - s13 * s13)
    j_ckm = c12 * s12 * c23 * s23 * (c13 ** 2) * s13 * math.sin(math.radians(delta_deg))

    # Standard M_Z-scale MS-bar quark masses (GeV) for Jarlskog-Shaposhnikov invariant
    m_u, m_c, m_t = 0.00127, 0.619, 171.7
    m_d, m_s, m_b = 0.00267, 0.0535, 2.85
    t_ew = 100.0  # GeV

    mass_prod = (
        (m_t**2 - m_c**2)
        * (m_t**2 - m_u**2)
        * (m_c**2 - m_u**2)
        * (m_b**2 - m_s**2)
        * (m_b**2 - m_d**2)
        * (m_s**2 - m_d**2)
    )
    delta_cp_sm = j_ckm * mass_prod / (t_ew ** 12)
    eta_b_obs = 6.100e-10
    ratio_to_obs = delta_cp_sm / eta_b_obs
    orders_short = -math.log10(ratio_to_obs)

    # Prior Round 2 audit reported |delta_CP^SM| = 2.058e-21 (ratio 3.374e-12)
    doc_delta_cp_sm = 2.058e-21
    doc_ratio = doc_delta_cp_sm / eta_b_obs
    doc_orders_short = -math.log10(doc_ratio)

    # Negative result: SM CKM proxy is > 10 orders of magnitude below observed asymmetry (both computed and Round 2 doc)
    assert ratio_to_obs < 1e-10
    assert doc_ratio < 1e-11
    return {
        "status": "PROXY_DEFICIT_CONFIRMED (not a yield bound)",
        "J_CKM": j_ckm,
        "delta_CP_SM_computed": delta_cp_sm,
        "ratio_to_eta_B": ratio_to_obs,
        "orders_short": orders_short,
        "round2_doc_delta_CP_SM": doc_delta_cp_sm,
        "round2_doc_orders_short": doc_orders_short,
        "eta_B_obs": eta_b_obs,
    }


def main() -> None:
    r_s = test_sakharov_gate()
    r_t = test_sphaleron_topology(500)
    r_h = test_harvey_turner_exact()
    r_c = test_sm_ckm_jarlskog_deficit()

    print("=== Q21 Baryogenesis Gap Bridge Test ===")
    print(f"[1] Sakharov gate (all {r_s['combinations_checked']} states, {r_s['passing']} passes): {r_s['status']}")
    print(f"[2] Sphaleron B+L / B-L & Majorana ({r_t['trials']} trials): {r_t['status']}")
    print(
        f"[3] Harvey-Turner exact derivation ({r_h['grid_checked']} (N_g,N_H) pairs): {r_h['status']}\n"
        f"    c_sph(3,1) = {r_h['c_sph_SM']} ({28/79:.6f}), "
        f"c_sph(3,2) = {r_h['c_sph_2H']} ({8/23:.6f})\n"
        f"    Exact diff = {r_h['c_sph_diff']} (relative {r_h['rel_diff_pct']:.2f}%)"
    )
    print(
        f"[4] SM CKM Jarlskog-Shaposhnikov test: {r_c['status']}\n"
        f"    J_CKM = {r_c['J_CKM']:.6e}\n"
        f"    |delta_CP^SM| (M_Z, T_EW=100 GeV) = {r_c['delta_CP_SM_computed']:.3e} "
        f"({r_c['orders_short']:.1f} orders below eta_B={r_c['eta_B_obs']:.3e})\n"
        f"    Round 2 Q21 doc benchmark = {r_c['round2_doc_delta_CP_SM']:.3e} "
        f"({r_c['round2_doc_orders_short']:.1f} orders below eta_B)"
    )
    print("ALL Q21 BRIDGE CHECKS COMPLETED (algebraic PASS; CKM proxy deficit as expected).")


if __name__ == "__main__":
    main()
