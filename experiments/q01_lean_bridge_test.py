#!/usr/bin/env python3
"""
Project Barbarosa — Q01 Companion Bridge Test (2027-01-01)
Maps directly to: formal/proposals/2027-01-01/Q01_SpacetimeCurvatureGap.lean

Tests:
  1. Part 1 (Option C vs Oct.clock_origin_superselection):
     - Group-shared quadrature averaging kills internal state vectors (0.0 err)
       while preserving link squared distances identically (0.0 err).
     - Independent per-node quadrature averaging destroys closeness between
       identical internal states, producing spurious positive distance 2||u||^2 > 0
       (HONEST NEGATIVE RESULT confirming Option C requires patch-shared origins).
  2. Part 2 (Generalized Kerr-Schild phase speed u & Cassini bound):
     - Exact phase independence over 500 random angles phi and frequencies omega.
     - Exact u = 1 outbound/inbound null delays and radial echo 1/(1 - v^2) matching GR.
     - Phase-null condition T + R/u = 0 on inbound light cone R = -T pins u = 1.
     - HONEST NEGATIVE RESULT: non-light phase speed u != 1 gives gamma_PPN = 1/u^2,
       violating Cassini |gamma_PPN - 1| < 2.3e-5 as soon as |u - 1| >= 1.15e-5.
  3. Part 3 (Option B local consistency & cocycle reduction):
     - Clock-origin offsets delta_j - delta_i obey exact 3-cycle cocycle closure.
     - Exact parameter reduction N(N-1)/2 -> N-1 verified across N = 2..100.
     - HONEST NEGATIVE RESULT: nonzero 3-cycle Sagnac/twist holonomy cannot be
       removed by any private clock-origin offsets (exact least-squares residual > 0).
     - HONEST NEGATIVE RESULT (regression check vs Option C note): 4 equal masses
       with locked phases give 16x extra delay instead of 4x (needs decoherence).
"""

from __future__ import annotations

import math
import random
from fractions import Fraction


def rot2(c: float, s: float, v: tuple[float, float]) -> tuple[float, float]:
    return (c * v[0] - s * v[1], s * v[0] + c * v[1])


def vec2_sub(u: tuple[float, float], v: tuple[float, float]) -> tuple[float, float]:
    return (u[0] - v[0], u[1] - v[1])


def vec2_add(u: tuple[float, float], v: tuple[float, float]) -> tuple[float, float]:
    return (u[0] + v[0], u[1] + v[1])


def norm_sq2(v: tuple[float, float]) -> float:
    return v[0] * v[0] + v[1] * v[1]


def kerr_schild_det(v: float, u: float, phi: float, T: float, R: float, S: float) -> float:
    c, s = math.cos(phi), math.sin(phi)
    w = v * (T + R / u)
    return T * T - R * R - S * S - (w * c) ** 2 - (w * s) ** 2


def main() -> None:
    rng = random.Random(2027010101)
    n_trials = 500

    # ------------------------------------------------------------------
    # Part 1: Option C vs Oct.clock_origin_superselection
    # ------------------------------------------------------------------
    max_state_avg_err = 0.0
    max_shared_dist_err = 0.0
    max_private_formula_err = 0.0
    identical_gap_violations = 0

    for _ in range(n_trials):
        delta = rng.uniform(-100.0, 100.0)
        c, s = math.cos(2.0 * delta), math.sin(2.0 * delta)
        u = (rng.uniform(-50.0, 50.0), rng.uniform(-50.0, 50.0))
        v = (rng.uniform(-50.0, 50.0), rng.uniform(-50.0, 50.0))

        # 1A/1B: Group-shared quadrature average
        avg_state = vec2_add(rot2(c, s, u), rot2(-c, -s, u))
        max_state_avg_err = max(max_state_avg_err, math.hypot(*avg_state))

        d_orig = norm_sq2(vec2_sub(u, v))
        d_shared = 0.5 * (
            norm_sq2(vec2_sub(rot2(c, s, u), rot2(c, s, v)))
            + norm_sq2(vec2_sub(rot2(-c, -s, u), rot2(-c, -s, v)))
        )
        max_shared_dist_err = max(max_shared_dist_err, abs(d_shared - d_orig))

        # 1C: Private per-node quadrature average (only u shifted)
        d_priv = 0.5 * (
            norm_sq2(vec2_sub(rot2(c, s, u), v))
            + norm_sq2(vec2_sub(rot2(-c, -s, u), v))
        )
        d_expected = norm_sq2(u) + norm_sq2(v)
        max_private_formula_err = max(max_private_formula_err, abs(d_priv - d_expected))

        # 1D: Identical nonzero states u == v
        d_id_priv = 0.5 * (
            norm_sq2(vec2_sub(rot2(c, s, u), u))
            + norm_sq2(vec2_sub(rot2(-c, -s, u), u))
        )
        if norm_sq2(u) > 1e-6 and d_id_priv <= 0.0:
            identical_gap_violations += 1

    # Exact integer Pythagorean witness: (c, s, d) = (3, 4, 5)
    c_i, s_i, d_i = 3, 4, 5
    assert c_i * c_i + s_i * s_i == d_i * d_i
    u_i, v_i = (7, -2), (1, 6)
    ru = (c_i * u_i[0] - s_i * u_i[1], s_i * u_i[0] + c_i * u_i[1])
    rv = (c_i * v_i[0] - s_i * v_i[1], s_i * v_i[0] + c_i * v_i[1])
    exact_shared_ok = (
        (ru[0] - rv[0]) ** 2 + (ru[1] - rv[1]) ** 2
        == d_i * d_i * ((u_i[0] - v_i[0]) ** 2 + (u_i[1] - v_i[1]) ** 2)
    )

    # ------------------------------------------------------------------
    # Part 2: Generalized Kerr-Schild phase speed u & Cassini bound
    # ------------------------------------------------------------------
    max_phase_err = 0.0
    max_echo_err = 0.0

    for _ in range(n_trials):
        v = rng.uniform(0.01, 0.90)
        u = rng.uniform(0.3, 3.0)
        phi = rng.uniform(-100.0, 100.0)
        T = rng.uniform(-10.0, 10.0)
        R = rng.uniform(-10.0, 10.0)
        S = rng.uniform(-10.0, 10.0)

        det_phi = kerr_schild_det(v, u, phi, T, R, S)
        det_ref = T * T - R * R - S * S - (v * (T + R / u)) ** 2
        max_phase_err = max(max_phase_err, abs(det_phi - det_ref))

        # u = 1 exact radial echo check
        t_out = 1.0
        t_in = (1.0 + v * v) / (1.0 - v * v)
        d_out = abs(kerr_schild_det(v, 1.0, phi, t_out, -1.0, 0.0))
        d_in = abs(kerr_schild_det(v, 1.0, phi, t_in, 1.0, 0.0))
        echo_sq = (1.0 - v * v) * ((t_out + t_in) / 2.0) ** 2
        target = 1.0 / (1.0 - v * v)
        max_echo_err = max(max_echo_err, d_out, d_in, abs(echo_sq - target))

    # Cassini bound check: |gamma_PPN - 1| < 2.3e-5 with gamma_PPN = 1/u^2
    cassini_limit = 2.3e-5
    u_sweep = [0.99, 0.999, 0.9999, 0.999985, 0.99999, 1.0, 1.00001, 1.001, 1.01]
    cassini_table = []
    for u_val in u_sweep:
        gamma = 1.0 / (u_val * u_val)
        err = abs(gamma - 1.0)
        cassini_table.append((u_val, gamma, err, err < cassini_limit))

    # ------------------------------------------------------------------
    # Part 3: Option B cocycle consistency & DOF reduction
    # ------------------------------------------------------------------
    max_cocycle_err = 0
    dof_ok = True
    for n in range(2, 101):
        pairs = n * (n - 1) // 2
        indep_cycles = (n - 1) * (n - 2) // 2
        if pairs - indep_cycles != n - 1:
            dof_ok = False
        if n * (n - 1) - (n - 1) * (n - 2) != 2 * (n - 1):
            dof_ok = False

    for _ in range(n_trials):
        dI, dJ, dK = (rng.randint(-10_000, 10_000) for _ in range(3))
        hol = (dJ - dI) + (dK - dJ) + (dI - dK)
        max_cocycle_err = max(max_cocycle_err, abs(hol))

    # Negative result: nonzero Sagnac/twist holonomy cannot be fit by clock offsets
    sagnac_a = (3, 5, 2)  # holonomy = 10 != 0
    sagnac_hol = sum(sagnac_a)
    min_sagnac_rss = Fraction(sagnac_hol * sagnac_hol, 3)

    # Negative result: 4 equal masses with identical internal phase -> 16x instead of 4x
    v_single = 0.05
    extra_1 = 1.0 / (1.0 - v_single ** 2) - 1.0
    extra_4_locked = 1.0 / (1.0 - (4.0 * v_single) ** 2) - 1.0
    locked_ratio = extra_4_locked / extra_1

    # ------------------------------------------------------------------
    # Report
    # ------------------------------------------------------------------
    print("=== Q01 Spacetime Curvature Gap — Companion Bridge Test ===")
    print(f"Trials per randomized check: {n_trials}")
    print("\n[Part 1] Option C vs Oct.clock_origin_superselection")
    print(f"  max_state_avg_err (expect 0):       {max_state_avg_err:.3e}")
    print(f"  max_shared_dist_err (expect 0):     {max_shared_dist_err:.3e}")
    print(f"  max_private_formula_err (expect 0): {max_private_formula_err:.3e}")
    print(f"  exact_int_3_4_5_witness:            {exact_shared_ok}")
    print(f"  identical_gap_violations (expect 0):{identical_gap_violations}")
    print("  NEGATIVE RESULT (confirmed): independent per-node averaging destroys")
    print("    closeness between identical internal states (spurious dist = 2||u||^2 > 0).")

    print("\n[Part 2] Kerr-Schild phase speed u & Cassini bound")
    print(f"  max_phase_independence_err:         {max_phase_err:.3e}")
    print(f"  max_u1_radial_echo_err:             {max_echo_err:.3e}")
    print("  Cassini sweep (|gamma_PPN - 1| < 2.3e-5, gamma = 1/u^2):")
    for u_val, gamma, err, ok in cassini_table:
        status = "PASS" if ok else "FAIL"
        print(f"    u={u_val:.6f}  gamma={gamma:.8f}  |g-1|={err:.2e}  [{status}]")
    print("  NEGATIVE RESULT (confirmed): non-light phase speed fails Cassini")
    print("    for |u - 1| >= ~1.15e-5; requires u = 1 (internal phase at c).")

    print("\n[Part 3] Option B 3-cycle cocycle consistency & DOF reduction")
    print(f"  dof_reduction_N2_to_100:            {dof_ok}")
    print(f"  max_clock_offset_cocycle_err:       {max_cocycle_err}")
    print(f"  Sagnac holonomy (3,5,2) = {sagnac_hol} -> min RSS = {min_sagnac_rss} (>{0})")
    print(f"  4-mass phase-locked extra delay ratio = {locked_ratio:.3f}x (linear target 4.000x)")
    print("  NEGATIVE RESULT (confirmed): nonzero loop holonomy cannot be absorbed by")
    print("    private clock offsets; phase-locked multi-mass interference overshoots ~4x.")

    all_pass = (
        max_state_avg_err < 1e-11
        and max_shared_dist_err < 1e-9
        and max_private_formula_err < 1e-9
        and exact_shared_ok
        and identical_gap_violations == 0
        and max_phase_err < 1e-11
        and max_echo_err < 1e-11
        and dof_ok
        and max_cocycle_err == 0
        and min_sagnac_rss > 0
    )
    print(f"\nOVERALL: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
