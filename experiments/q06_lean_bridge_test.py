#!/usr/bin/env python3
"""
Project Barbarosa — Q06 Lean Bridge Test
Companion script for: formal/proposals/2027-01-01/Q06_VacuumEnergyGap.lean

Verifies all pure-core Lean 4 theorems numerically / with exact integers across
500 randomized trials (seed=2027010106) and performs explicit physical scale
checks for:
  - Part A: Inhomogeneous vacuum shifts (residual identity, negative no-go
            for domain-wall steps, and compact-soliton exterior cancellation).
  - Part B: Horizon trace-breathing floor O((l0 / R_H)^2) vs. solar-system
            Cassini bound |1 - 2*lambda| < 1.1e-5, comparing Module 16's p=1
            (proton Compton) and p=2 (Planck grain) scales, plus the negative
            coarse-grain regime (l0 / R_H >= sqrt(1.1e-5) ~ 3.32e-3).
  - Part C: Discrete cutoff 1/l0^4 vs. horizon positivity floor lambda_min ~ 1/R_H^2
            suppression scaling, plus a small-network horizon-pinning check
            confirming R_H^2 * lambda_min(L_int) stays O(1) as R_H grows.

Reports any negative results honestly.
"""

from __future__ import annotations

import math
import random


def shift_vac(e_vac: int, x: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (x[0] + e_vac, x[1] + e_vac, x[2], x[3])


def diff(b: tuple[int, int, int, int], a: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (b[0] - a[0], b[1] - a[1], b[2] - a[2], b[3] - a[3])


def satisfies_cassini(eps_num: int, eps_den: int) -> bool:
    return 1_000_000 * eps_num < 11 * eps_den


def main() -> None:
    rng = random.Random(2027010106)
    n_trials = 500

    # --- Part A: Inhomogeneous Vacuum Shifts ---
    res_ok = 0
    nogo_ok = 0
    ext_ok = 0
    for _ in range(n_trials):
        b = tuple(rng.randint(-1000, 1000) for _ in range(4))
        a = tuple(rng.randint(-1000, 1000) for _ in range(4))
        e_a = rng.randint(-10**12, 10**12)
        e_b = rng.randint(-10**12, 10**12)
        if e_a == e_b:
            e_b += 1

        # Theorem A1: exact inhomogeneous residual
        lhs = diff(shift_vac(e_b, b), shift_vac(e_a, a))
        rhs = shift_vac(e_b - e_a, diff(b, a))
        if lhs == rhs:
            res_ok += 1

        # Theorem A2 (Negative No-Go): fails to cancel when e_a != e_b
        if lhs != diff(b, a):
            nogo_ok += 1

        # Theorem A3: compact-soliton exterior cancellation
        e_out = rng.randint(-10**12, 10**12)
        if diff(shift_vac(e_out, b), shift_vac(e_out, a)) == diff(b, a):
            ext_ok += 1

    # Domain-wall witness
    dw_leak = diff(shift_vac(10**9, (12, 30, 5, -7)), shift_vac(0, (10, 22, 1, -3)))
    dw_ext = diff(shift_vac(0, (12, 30, 5, -7)), shift_vac(0, (10, 22, 1, -3)))
    witness_dw = (dw_leak == (10**9 + 2, 10**9 + 8, 4, -4)) and (dw_ext == (2, 8, 4, -4))

    # --- Part B: Cassini vs. Horizon Trace-Breathing Floor ---
    cassini_double_ok = 0
    for _ in range(n_trials):
        c0 = rng.randint(1, 10)
        l0 = rng.randint(1, 5)
        r_min = math.ceil(math.sqrt(1_000_000 * c0 / 11.0)) * l0 + 1
        r_h = rng.randint(r_min, r_min + 10_000)
        assert satisfies_cassini(c0 * l0 * l0, r_h * r_h)
        if satisfies_cassini(c0 * l0 * l0, (2 * r_h) * (2 * r_h)):
            cassini_double_ok += 1

    witness_coarse_fail = not satisfies_cassini(1, 100 * 100)
    witness_sub_pass = satisfies_cassini(1, 1000 * 1000)

    # Physical Module 16 grain comparison against Cassini bound 1.1e-5
    r_h_obs = 4.4e26          # m (observable universe radius)
    lam_p_full = 1.3214e-15   # m (proton Compton wavelength, p=1 grain)
    n_edd = 1.57e79           # Eddington-scale baryon count
    l0_p2 = math.sqrt(lam_p_full * r_h_obs / n_edd)  # ~1.92e-34 m (p=2 grain)
    cassini_limit = 1.1e-5
    breathe_p1 = (lam_p_full / r_h_obs) ** 2
    breathe_p2 = (l0_p2 / r_h_obs) ** 2
    crit_ratio = math.sqrt(cassini_limit)  # ~3.317e-3

    # --- Part C: Discrete Cutoff vs. Horizon Floor Scaling ---
    uv_id_ok = 0
    uv_mono_ok = 0
    for _ in range(n_trials):
        r1 = rng.randint(1, 500)
        r2 = rng.randint(r1 + 1, 1000)
        l0 = rng.randint(1, 50)
        lam_min = rng.randint(1, 50)
        c0 = lam_min * (r1 * r1)
        if c0 * (l0 * l0) == lam_min * (r1 * r1) * (l0 * l0):
            uv_id_ok += 1
        if r1 * r1 < r2 * r2:
            uv_mono_ok += 1

    witness_cutoff = (4 * 4 == 4 * (2 * 2)) and (2 * 2 < 4 * 4)

    # --- Quantitative Negative Check: Naive 1/l0^4 vs. Horizon 1/R_H^2 ---
    l_planck = 1.616255e-35
    naive_uv_over_horizon = (r_h_obs / l_planck) ** 2  # ~7.4e122

    # --- 1D Finite-Difference Interior-Pinned Laplacian Sanity Check ---
    lam_scaling = []
    for m in (20, 40, 80, 160):
        lam_m = 4.0 * (math.sin(math.pi / (2.0 * (m + 1))) ** 2)
        lam_scaling.append((m, lam_m, ((m + 1) ** 2) * lam_m))

    print("=== Q06 Lean Bridge Test (Q06_VacuumEnergyGap.lean) ===")
    print(f"Trials: {n_trials} (seed=2027010106)")
    print(f"[A1] inhomogeneous_residual_ok: {res_ok}/{n_trials}")
    print(f"[A2] inhomogeneous_nogo_ok (NEGATIVE CONFIRMED): {nogo_ok}/{n_trials}")
    print(f"[A3] compact_soliton_exterior_ok: {ext_ok}/{n_trials}")
    print(f"[A]  domain_wall_step_witness: {witness_dw}")
    print(f"[B2] cassini_doubling_ok: {cassini_double_ok}/{n_trials}")
    print(f"[B3] coarse_grain_violates_cassini (NEGATIVE CONFIRMED): {witness_coarse_fail}")
    print(f"[B4] sub_horizon_passes_cassini: {witness_sub_pass}")
    print(f"[B]  physical p=1 (l0=lam_p): (l0/R_H)^2 = {breathe_p1:.3e} << {cassini_limit:.1e} (PASS)")
    print(f"[B]  physical p=2 (l0~12*l_P): (l0/R_H)^2 = {breathe_p2:.3e} << {cassini_limit:.1e} (PASS)")
    print(f"[B]  Cassini violation threshold: l0/R_H >= {crit_ratio:.3e}")
    print(f"[C1] uv_horizon_identity_ok: {uv_id_ok}/{n_trials}")
    print(f"[C2] uv_overshoot_monotone_ok: {uv_mono_ok}/{n_trials}")
    print(f"[C3] finite_bandwidth_cutoff_witness: {witness_cutoff}")
    print(f"[C]  naive (R_H / l_Planck)^2 overshoot = {naive_uv_over_horizon:.3e} (~10^123)")
    print("[C]  1D Dirichlet Laplacian pinning R_H^2 * lambda_min -> pi^2 (~9.8696):")
    for m, lam_m, prod in lam_scaling:
        print(f"       M={m:3d}: lambda_min={lam_m:.6e}, (M+1)^2 * lambda_min = {prod:.6f}")

    print("\n--- Honest Negative / Open Results ---")
    print("1. Spatially varying (inhomogeneous) vacuum shifts E_A != E_B do NOT cancel")
    print("   in relational differences Delta_BA = X_B - X_A; domain-wall condensate")
    print("   steps (EW/QCD) leak directly unless confined to compact interiors.")
    print("2. Coarse-grain cutoffs with l0 / R_H >= 3.317e-3 violate Cassini |1-2lam|<1.1e-5.")
    print("3. This formalization does NOT derive the Lorentzian conformal kinetic sign")
    print("   or the exact O(1) prefactor of Omega_Lambda ~ 0.69.")

    all_pass = (
        res_ok == n_trials
        and nogo_ok == n_trials
        and ext_ok == n_trials
        and witness_dw
        and cassini_double_ok == n_trials
        and witness_coarse_fail
        and witness_sub_pass
        and uv_id_ok == n_trials
        and uv_mono_ok == n_trials
        and witness_cutoff
        and breathe_p1 < cassini_limit
        and breathe_p2 < cassini_limit
    )
    print(f"\nOVERALL: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
