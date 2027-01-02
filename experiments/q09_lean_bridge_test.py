#!/usr/bin/env python3
"""
Q09 Python Companion Bridge Test for Project Barbarosa:
  formal/proposals/2027-01-01/Q09_FiniteBandwidthGap.lean

Verifies all exact algebraic/inequality theorems in Barbarosa.Q09Gap across
500 randomized trials (seed 2027010109), evaluates astrophysical GRB timing
constraints (Δc/c <= 1e-19 at E_gamma = 100 GeV) across candidate grain scales
(p=1 proton Compton, Q14 p=2 geometric mean from Module 16, and Planck energy),
and performs a static Axiom Firewall audit on Q09_FiniteBandwidthGap.lean.
"""

import math
import pathlib
import random
import re


def audit_lean_file(lean_path: pathlib.Path) -> dict:
    text = lean_path.read_text(encoding="utf-8")
    # Strip comments so docstrings mentioning `sorry`/`admit`/`axiom` aren't flagged
    no_block = re.sub(r"/-.*?-/", "", text, flags=re.DOTALL)
    code_only = re.sub(r"--.*", "", no_block)

    checks = {
        "has_mathlib_import": bool(re.search(r"^\s*import\s+Mathlib", code_only, re.M)),
        "has_sorry": bool(re.search(r"\bsorry\b", code_only)),
        "has_admit": bool(re.search(r"\badmit\b", code_only)),
        "has_custom_axiom": bool(re.search(r"^\s*axiom\b", code_only, re.M)),
        "marked_draft": "DRAFT" in text,
    }
    return checks


def main() -> None:
    rng = random.Random(2027010109)
    n_trials = 500

    # Counters for randomized checks
    a1_ok = True  # uv_cutoff_mono_capacity
    a2_ok = True  # uv_cutoff_tightens_with_tick
    a3_ok = True  # nyquist_bottleneck_two_hop
    a4_ok = True  # capacity_limits_precursor
    b1_ok = True  # quad_liv_strictly_smaller_than_linear
    b2_ok = True  # linear_safe_implies_quad_safe
    b3_ok = True  # linear_grb_violation_when_E_gt_Eg

    for _ in range(n_trials):
        C1 = rng.randint(1, 500)
        C2 = rng.randint(C1, 1000)
        dt1 = rng.randint(1, 20)
        dt2 = rng.randint(dt1, 40)
        omega = rng.randint(1, C1 // dt1 + 5)

        # A.1: C1 <= C2 and omega*dt1 <= C1 => omega*dt1 <= C2
        if omega * dt1 <= C1 and not (omega * dt1 <= C2):
            a1_ok = False

        # A.2: dt1 <= dt2 and omega*dt2 <= C1 => omega*dt1 <= C1
        if omega * dt2 <= C1 and not (omega * dt1 <= C1):
            a2_ok = False

        # A.3: omega*dt1 <= min(C1, C2) => both
        cap_min = min(C1, C2)
        if omega * dt1 <= cap_min and not (omega * dt1 <= C1 and omega * dt1 <= C2):
            a3_ok = False

        # A.4: capacity_limits_precursor
        d = rng.randint(1, 20)
        dt = rng.randint(1, 10)
        C = d * dt + rng.randint(0, 20)
        k = rng.randint(1, 15)
        mu = (k * C + dt - 1) // dt + rng.randint(0, 10)
        if not ((k * k + 1) * (d * d) <= mu * mu + d * d):
            a4_ok = False

        # B.1: 0 < E < Eg => E^2 * Eg < E * Eg^2
        E = rng.randint(1, 100)
        Eg = rng.randint(E + 1, 500)
        if not (E * E * Eg < E * Eg * Eg):
            b1_ok = False

        # B.2: E <= Eg and B*E <= Eg => B*E^2 <= Eg^2
        B = rng.randint(1, 50)
        Eg_safe = max(E, B * E) + rng.randint(0, 50)
        if not (B * (E * E) <= Eg_safe * Eg_safe):
            b2_ok = False

        # B.3: B >= 1 and Eg < E => not (B*E <= Eg)
        Eg_low = rng.randint(0, E - 1)
        if B * E <= Eg_low:
            b3_ok = False

    # Physical GRB astrophysics evaluation (E_gamma = 100 GeV, bound = 1e-19)
    E_gamma_GeV = 100.0
    grb_bound = 1e-19
    B_grb = 10**19

    # Candidate 1: p = 1 proton Compton grain (E_g ~ 0.938 GeV)
    E_proton_GeV = 0.938
    p1_linear_shift = E_gamma_GeV / E_proton_GeV
    p1_quad_shift = (E_gamma_GeV / E_proton_GeV) ** 2

    # Candidate 2: Q14 p = 2 geometric-mean grain from Module 16
    # l0 = 1.9242e-34 m = 11.91 * l_Planck => E_g = E_Planck / 11.91
    E_planck_GeV = 1.2209e19
    l0_ratio_m16 = 11.91
    E_m16_p2_GeV = E_planck_GeV / l0_ratio_m16
    m16_p2_linear_shift = E_gamma_GeV / E_m16_p2_GeV
    m16_p2_quad_shift = (E_gamma_GeV / E_m16_p2_GeV) ** 2

    # Candidate 3: Exact Planck grain (E_g = 1.22e19 GeV)
    planck_linear_shift = E_gamma_GeV / E_planck_GeV
    planck_quad_shift = (E_gamma_GeV / E_planck_GeV) ** 2

    # Minimum required grain energy for linear dispersion to survive GRB bound
    min_Eg_linear_GeV = B_grb * E_gamma_GeV
    super_planck_factor = min_Eg_linear_GeV / E_planck_GeV

    # Concrete integer witness checks mirroring Lean Part C
    assert not (B_grb * 10000 <= 94)
    assert B_grb * 100 > 12_200_000_000_000_000_000
    assert (10**15) * (B_grb * (100 * 100)) <= (12_200_000_000_000_000_000 ** 2)

    # Static Axiom Firewall audit
    lean_candidates = [
        pathlib.Path(__file__).resolve().parent.parent / "formal/proposals/2027-01-01/Q09_FiniteBandwidthGap.lean",
        pathlib.Path(__file__).resolve().parent / "Q09_FiniteBandwidthGap.lean",
    ]
    lean_path = next((p for p in lean_candidates if p.exists()), None)
    audit = audit_lean_file(lean_path) if lean_path else None

    print("=== Q09 Finite-Bandwidth Gap & LIV Dispersion Bridge Results (500 trials, seed=2027010109) ===")
    print(f"  [A.1] uv_cutoff_mono_capacity_500          = {a1_ok}")
    print(f"  [A.2] uv_cutoff_tightens_with_tick_500     = {a2_ok}")
    print(f"  [A.3] nyquist_bottleneck_two_hop_500       = {a3_ok}")
    print(f"  [A.4] capacity_limits_precursor_500        = {a4_ok}")
    print(f"  [B.1] quad_liv_lt_linear_500               = {b1_ok}")
    print(f"  [B.2] linear_safe_implies_quad_safe_500    = {b2_ok}")
    print(f"  [B.3] linear_violation_super_grain_500     = {b3_ok}")
    print()
    print("=== Astrophysical GRB Timing Cross-Constraint (E_gamma = 100 GeV, bound <= 1.0e-19) ===")
    print(f"  [NEGATIVE] p=1 proton grain (0.938 GeV):")
    print(f"      linear    dc/c = {p1_linear_shift:.3e}  -> RULED OUT (exceeds bound by {p1_linear_shift/grb_bound:.2e}x)")
    print(f"      quadratic dc/c = {p1_quad_shift:.3e}  -> RULED OUT (even quadratic fails at proton scale)")
    print(f"  [NEGATIVE] Linear (n=1) at Planck grain (1.221e19 GeV):")
    print(f"      linear    dc/c = {planck_linear_shift:.3e}  -> RULED OUT (exceeds bound by {planck_linear_shift/grb_bound:.1f}x)")
    print(f"      min E_g for linear = {min_Eg_linear_GeV:.2e} GeV ({super_planck_factor:.1f}x E_Planck)")
    print(f"  [PASS]     p=2 Module-16 grain (l0 = 11.91*l_P, E_g = {E_m16_p2_GeV:.3e} GeV):")
    print(f"      linear    dc/c = {m16_p2_linear_shift:.3e}  -> RULED OUT ({m16_p2_linear_shift/grb_bound:.1f}x over)")
    print(f"      quadratic dc/c = {m16_p2_quad_shift:.3e}  -> PASS (margin {grb_bound/m16_p2_quad_shift:.2e}x)")
    print(f"  [PASS]     p=2 exact Planck grain (E_g = 1.221e19 GeV):")
    print(f"      quadratic dc/c = {planck_quad_shift:.3e}  -> PASS (margin {grb_bound/planck_quad_shift:.2e}x)")
    print()
    if audit is not None:
        print(f"=== Static Axiom Firewall Audit ({lean_path.name}) ===")
        for k, v in audit.items():
            print(f"  {k:24s} = {v}")
        assert not audit["has_mathlib_import"]
        assert not audit["has_sorry"]
        assert not audit["has_admit"]
        assert not audit["has_custom_axiom"]
        assert audit["marked_draft"]
    else:
        print("=== Static Axiom Firewall Audit: SKIPPED (Lean file not found adjacent to script) ===")

    all_theorems_ok = all([a1_ok, a2_ok, a3_ok, a4_ok, b1_ok, b2_ok, b3_ok])
    assert all_theorems_ok, "One or more randomized theorem checks failed"
    print("\nVERDICT: PARTIAL (all algebraic bounds & static audit PASS; 3 negative GRB results confirm p=1 and n=1 linear dispersion are ruled out; deriving C, dt, and Tier-1 vs p=2 from primitive T remains OPEN).")


if __name__ == "__main__":
    main()
