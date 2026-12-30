#!/usr/bin/env python3
"""
Falsification & scaling benchmark for the Electromagnetism-Gravity relation
and strength-ratio mechanisms in an all-to-all 2x2 Hermitian state network.

Axiom-Firewall discipline:
  - No spatial coordinates or 1/r potentials are assumed in network operators.
  - Pairwise mismatches use pure 2x2 determinants: mu_ij^2 = -det(X_i - X_j).
  - Bare couplings are strictly short-range Gaussian overlaps in mu_ij.

Tests:
  1. 3-Node U(1) Loop Phase & Private-Phase Gauge Firewall (Lorentz sign table).
  2. Coupling-Order Hierarchy (Idea B): Linear O(g) EM vs Quadratic O(g^2) Gravity.
  3. Cosmic Crowd-Stiffness Dilution (Idea A / Mach-Sciama Denominator):
     Measures dimensionless background-to-pair load Phi_bg / G_pair for
     all-positive watch load (m_k = +1) vs neutral signed-winding sea (q_k = +/-1)
     at fixed microscopic overlap scale ell_0:
       (3A) Fixed horizon R_H = 6.0, increasing N -> tests linear ~ N^1.0 scaling.
       (3B) Fixed density (expanding horizon R_H ~ N^(1/3)) -> tests ~ N^(2/3) ~ R_H^2.
"""

from __future__ import annotations
import numpy as np

SIGMA_1 = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
SIGMA_2 = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
SIGMA_3 = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)


def traceless_herm2(c: np.ndarray) -> np.ndarray:
    c = np.atleast_2d(np.asarray(c, dtype=np.float64))
    return (
        c[:, 0, None, None] * SIGMA_1
        + c[:, 1, None, None] * SIGMA_2
        + c[:, 2, None, None] * SIGMA_3
    )


def algebraic_mismatch_matrix(states: np.ndarray) -> np.ndarray:
    d00 = states[:, None, 0, 0] - states[None, :, 0, 0]
    d11 = states[:, None, 1, 1] - states[None, :, 1, 1]
    d01 = states[:, None, 0, 1] - states[None, :, 0, 1]
    d10 = states[:, None, 1, 0] - states[None, :, 1, 0]
    neg_det = -np.real(d00 * d11 - d01 * d10)
    return np.sqrt(np.maximum(0.0, neg_det))


def effective_triangle_weight(
    g_ab: float,
    g_ac: float,
    g_cb: float,
    d_c: float,
    phi_ab: float,
    phi_bc: float,
    phi_ca: float,
    q: int,
    theta_a: float = 0.0,
    theta_b: float = 0.0,
    theta_c: float = 0.0,
    reverse_leg: bool = False,
) -> tuple[float, float]:
    p_ab = phi_ab + (theta_b - theta_a)
    p_bc = phi_bc + (theta_c - theta_b)
    p_ca = phi_ca + (theta_a - theta_c)

    if not reverse_leg:
        amp_direct = g_ab * np.exp(1j * q * p_ab)
        amp_via_c = 1j * (g_ac * g_cb / d_c) * np.exp(1j * q * (-p_ca - p_bc))
    else:
        amp_direct = g_ab * np.exp(1j * q * (-p_ab))
        amp_via_c = 1j * (g_cb * g_ac / d_c) * np.exp(1j * q * (p_bc + p_ca))

    weight_sq = float(np.abs(amp_direct + amp_via_c) ** 2)
    eps_grav_a = float((g_ac ** 2) / d_c)
    return weight_sq, eps_grav_a


def build_degree_balanced_operator(
    states: np.ndarray, ell_0: float = 1.35, kappa: float = 0.15
) -> tuple[np.ndarray, np.ndarray]:
    mu = algebraic_mismatch_matrix(states)
    g_mat = kappa * np.exp(-0.5 * (mu / ell_0) ** 2)
    np.fill_diagonal(g_mat, 0.0)

    deg = g_mat.sum(axis=1)
    bulk_deg = float(np.percentile(deg, 80))
    diag_stiffness = np.maximum(deg, bulk_deg) + 1e-6
    l_bal = np.diag(diag_stiffness) - g_mat
    return mu, l_bal


def run_em_gravity_tests() -> None:
    rng = np.random.default_rng(2026)
    print("=" * 80)
    print("PROJECT BARBAROSA — EM / GRAVITY LOOP-PHASE & RATIO FALSIFICATION SUITE")
    print("=" * 80)

    # ---------------------------------------------------------------------
    # TEST 1: U(1) Private-Phase Firewall & Lorentz-Force Sign Table
    # ---------------------------------------------------------------------
    g_ab, g_ac, g_cb, d_c = 0.50, 0.30, 0.30, 1.00
    phi_ab, phi_bc, phi_ca = 0.70, -0.35, (0.5 * np.pi - 0.35)  # sum = +pi/2

    w_base, eps_base = effective_triangle_weight(
        g_ab, g_ac, g_cb, d_c, phi_ab, phi_bc, phi_ca, q=+1
    )
    w_gauged, eps_gauged = effective_triangle_weight(
        g_ab, g_ac, g_cb, d_c, phi_ab, phi_bc, phi_ca, q=+1,
        theta_a=8142.7, theta_b=-39104.2, theta_c=12991.5
    )
    gauge_drift = max(abs(w_base - w_gauged), abs(eps_base - eps_gauged))

    print("\n[TEST 1] 3-Node U(1) Phase Firewall & Directional/Charge Sign Table")
    print(f"  Loop flux Phi_ABC = +pi/2 | Private phase gauge drift: {gauge_drift:.2e}")
    cases = [
        ("Neutral  (q =  0), Outbound A -> B", 0, False),
        ("Neutral  (q =  0), Return   B -> A", 0, True),
        ("Positive (q = +1), Outbound A -> B", +1, False),
        ("Positive (q = +1), Return   B -> A", +1, True),
        ("Negative (q = -1), Outbound A -> B", -1, False),
        ("Negative (q = -1), Return   B -> A", -1, True),
    ]
    w_neutral, _ = effective_triangle_weight(
        g_ab, g_ac, g_cb, d_c, phi_ab, phi_bc, phi_ca, q=0
    )
    for label, q_val, rev in cases:
        w_sq, eg = effective_triangle_weight(
            g_ab, g_ac, g_cb, d_c, phi_ab, phi_bc, phi_ca, q=q_val, reverse_leg=rev
        )
        delta_em = w_sq - w_neutral
        print(f"  {label:<36} | EM shift = {delta_em:+.5f} | Grav drain = +{eg:.5f}")

    # ---------------------------------------------------------------------
    # TEST 2: Idea B — First-Order O(g) EM vs Second-Order O(g^2) Gravity
    # ---------------------------------------------------------------------
    print("\n[TEST 2] Coupling-Order Hierarchy (Weak-Link Scaling as g_step -> 0)")
    print(f"  {'Step coupling g':>15} | {'Rel EM Shift':>15} | {'Grav Drain':>15} | {'EM / Grav Ratio':>16}")
    print("  " + "-" * 68)
    for g_s in [1e-1, 1e-2, 1e-3, 1e-4]:
        w_pos, eg = effective_triangle_weight(
            g_ab=g_s, g_ac=g_s, g_cb=g_s, d_c=1.0,
            phi_ab=0.0, phi_bc=0.0, phi_ca=0.5 * np.pi, q=+1
        )
        w_neu, _ = effective_triangle_weight(
            g_ab=g_s, g_ac=g_s, g_cb=g_s, d_c=1.0,
            phi_ab=0.0, phi_bc=0.0, phi_ca=0.5 * np.pi, q=0
        )
        em_rel = abs(w_pos - w_neu) / (g_s ** 2)
        grav_rel = eg
        print(f"  {g_s:15.1e} | {em_rel:15.4e} | {grav_rel:15.4e} | {em_rel / grav_rel:15.2f}x")

    # ---------------------------------------------------------------------
    # TEST 3A: Fixed Horizon R_H = 6.0, Fixed ell_0 = 1.35, Increasing N
    # ---------------------------------------------------------------------
    print("\n[TEST 3A] Crowd-Stiffness Dilution at Fixed Horizon (R_H = 6.0, ell_0 = 1.35)")
    print("  Dimensionless Background-to-Pair Load: (Cosmic Bg Potential) / (1-Particle Pair Potential)")
    print(f"  {'Crowd N':>7} | {'Grav Bg / Pair':>15} | {'Mean EM Bg / Pair':>18} | {'RMS |EM| / Pair':>16} | {'Bound-Dipole |EM|':>17}")
    print("  " + "-" * 83)

    n_list = [300, 600, 1200, 2400]
    grav_ratios_fixed_r = []
    for n_sea in n_list:
        r_box = 6.0
        dirs = rng.normal(size=(n_sea, 3))
        dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
        radii = r_box * (rng.random(n_sea) ** (1.0 / 3.0))
        coords_sea = dirs * radii[:, None]
        x_sea = traceless_herm2(coords_sea)

        x_sp = traceless_herm2(np.array([[-1.0, 0.0, 0.0], [+1.0, 0.0, 0.0]]))
        states = np.concatenate([x_sea, x_sp], axis=0)
        idx_s, idx_p = n_sea, n_sea + 1

        _, l_bal = build_degree_balanced_operator(states, ell_0=1.35, kappa=0.15)

        # Solve single column at Probe P by symmetry of L_bal: (L^-1)_Pk = (L^-1)_kP
        rhs_p = np.zeros(len(states))
        rhs_p[idx_p] = 1.0
        green_p = np.linalg.solve(l_bal, rhs_p)

        g_pair = float(green_p[idx_s])
        g_sea = green_p[:n_sea]

        # All-positive gravitational crowd load vs single-particle pair pull
        grav_load_ratio = float(np.sum(g_sea) / g_pair)
        grav_ratios_fixed_r.append(grav_load_ratio)

        # Random neutral plasma (+/-1)
        em_means, em_abs = [], []
        for _ in range(40):
            q_rand = np.ones(n_sea)
            q_rand[n_sea // 2 :] = -1.0
            rng.shuffle(q_rand)
            val = float(np.dot(g_sea, q_rand) / g_pair)
            em_means.append(val)
            em_abs.append(abs(val))

        # Locally bound neutral atoms (+/- pairs separated by d_atom = 0.05)
        n_pairs = n_sea // 2
        c_plus = coords_sea[:n_pairs]
        offsets = rng.normal(size=(n_pairs, 3))
        offsets /= np.linalg.norm(offsets, axis=1, keepdims=True)
        c_minus = c_plus + 0.05 * offsets
        states_atoms = np.concatenate(
            [traceless_herm2(c_plus), traceless_herm2(c_minus), x_sp], axis=0
        )
        _, l_atoms = build_degree_balanced_operator(states_atoms, ell_0=1.35, kappa=0.15)
        rhs_pa = np.zeros(len(states_atoms))
        rhs_pa[n_sea + 1] = 1.0
        gp_atoms = np.linalg.solve(l_atoms, rhs_pa)
        q_atoms = np.concatenate([np.ones(n_pairs), -np.ones(n_pairs)])
        dipole_ratio = abs(float(np.dot(gp_atoms[:n_sea], q_atoms) / gp_atoms[n_sea]))

        print(
            f"  {n_sea:7d} | {grav_load_ratio:14.1f}x | {np.mean(em_means):+17.2f}x | {np.mean(em_abs):15.1f}x | {dipole_ratio:16.2f}x"
        )

    slope_fixed_r = float(np.polyfit(np.log(n_list), np.log(grav_ratios_fixed_r), 1)[0])
    print("  " + "-" * 83)
    print(f"  Fixed-Horizon Exponent d(ln[Grav_Bg/Pair])/d(ln N): {slope_fixed_r:.3f} (analytic N/R_H target = 1.000)")

    # ---------------------------------------------------------------------
    # TEST 3B: Fixed Density (Expanding Horizon R_H ~ N^(1/3)), ell_0 = 1.35
    # ---------------------------------------------------------------------
    print("\n[TEST 3B] Expanding Horizon at Constant Density (R_H ~ N^(1/3) -> target N / R_H ~ N^(2/3))")
    grav_ratios_exp_r = []
    for n_sea in n_list:
        r_box = 4.2 * ((n_sea / 300.0) ** (1.0 / 3.0))
        dirs = rng.normal(size=(n_sea, 3))
        dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
        radii = r_box * (rng.random(n_sea) ** (1.0 / 3.0))
        x_sea = traceless_herm2(dirs * radii[:, None])
        x_sp = traceless_herm2(np.array([[-1.0, 0.0, 0.0], [+1.0, 0.0, 0.0]]))
        states = np.concatenate([x_sea, x_sp], axis=0)
        _, l_bal = build_degree_balanced_operator(states, ell_0=1.35, kappa=0.15)
        rhs_p = np.zeros(len(states))
        rhs_p[n_sea + 1] = 1.0
        gp = np.linalg.solve(l_bal, rhs_p)
        ratio_exp = float(np.sum(gp[:n_sea]) / gp[n_sea])
        grav_ratios_exp_r.append(ratio_exp)
        print(f"  Crowd N = {n_sea:4d} (R_H = {r_box:4.2f}) | Grav Bg / Pair = {ratio_exp:8.1f}x")

    slope_exp_r = float(np.polyfit(np.log(n_list), np.log(grav_ratios_exp_r), 1)[0])
    print(f"  Constant-Density Exponent d(ln[Grav_Bg/Pair])/d(ln N): {slope_exp_r:.3f} (analytic N^(2/3) target = 0.667)")
    print("=" * 80)


if __name__ == "__main__":
    run_em_gravity_tests()
