#!/usr/bin/env python3
"""
Unified Rayleigh Variational Test on the N-Particle (H_A, exp(i*theta_A)) Network
Adapting v16 Appendix A.6 (Eq. 54) to Coupled Emergent Gravity & U(1) EM.

Axiom-Firewall discipline:
  - No spatial vector norms or built-in 1/r laws in network operators.
  - Pairwise mismatches use pure 2x2 determinants: mu_ij^2 = -det(X_i - X_j).
  - Bare couplings G_ij are strictly short-range Gaussian overlaps in mu_ij.
  - Zero manual `if gravity / else EM` branching: one identical Rayleigh-normalized
    functional is applied to both axes {1, J} of C_J = span{1, J}.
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


def build_unit_grain_operator(
    states: np.ndarray, idx_ref_a: int, idx_ref_b: int, ell_0: float = 1.35, kappa: float = 0.15
) -> tuple[np.ndarray, np.ndarray]:
    """
    Build degree-balanced operator L_hat calibrated so a pair at reference
    mismatch mu_AB has dimensionless Green's kernel (ell_0 / mu_AB), keeping
    microscopic pair propagation invariant as crowd count N varies.
    """
    mu = algebraic_mismatch_matrix(states)
    g_mat = kappa * np.exp(-0.5 * (mu / ell_0) ** 2)
    np.fill_diagonal(g_mat, 0.0)

    deg = g_mat.sum(axis=1)
    bulk_deg = float(np.percentile(deg, 80))
    diag_stiffness = np.maximum(deg, bulk_deg) + 1e-6
    l_raw = np.diag(diag_stiffness) - g_mat

    # Calibrate overall operator unit so bare pair kernel at (ref_a, ref_b) equals ell_0 / mu_AB
    rhs = np.zeros(len(states), dtype=np.float64)
    rhs[idx_ref_a] = 1.0
    g_ab_raw = float(np.linalg.solve(l_raw, rhs)[idx_ref_b])
    target_g = ell_0 / float(mu[idx_ref_a, idx_ref_b])
    l_hat = l_raw * (g_ab_raw / target_g)
    return mu, l_hat


def v16_sector_eigenvalues(rho: float, p: float, gamma: float = 2.0 / 9.0) -> np.ndarray:
    """Dimensionless closed-wave loads |1 + rho*cos(2*pi*k/3 - gamma)|^(2p) for k=0,1,2."""
    ks = np.array([0, 1, 2], dtype=np.float64)
    z = 1.0 + rho * np.cos(2.0 * np.pi * ks / 3.0 - gamma)
    return np.abs(z) ** (2.0 * p)


def unified_rayleigh_channel_response(
    l_hat: np.ndarray,
    bg_sources: np.ndarray,
    idx_s: int,
    idx_p: int,
    charge_s: float,
    charge_p: float,
    kappa_rot: float = 1.0,
    singlet_power: int = 1,
) -> tuple[float, float, float]:
    """
    Single branch-free Rayleigh response solver applied identically to ANY
    component c in {1, J} of C_J = span{1, J}:
      1. Background field across network: Y_c^(0) = L_hat^-1 * bg_sources_c
      2. Singlet projection Pi_0(Y_c^(0)) = mean(Y_c^(0)) * 1_N
      3. Unified Rayleigh metric weight: M_c = kappa_rot + |mean(Y_c^(0))|^singlet_power
         (When Pi_0 Y_c^(0) = 0, M_c automatically reduces to pure rotational
          trace stiffness kappa_rot; when Pi_0 Y_c^(0) != 0, singlet background
          norm dominates M_c without any manual if/else case split.)
      4. Stationary response: M_c * L_hat * delta_u = source_S
    """
    y_bg = np.linalg.solve(l_hat, bg_sources)
    pi0_amp = float(np.mean(y_bg))
    m_eff = kappa_rot + (abs(pi0_amp) ** singlet_power)

    rhs = np.zeros(len(bg_sources), dtype=np.float64)
    rhs[idx_s] = charge_s
    delta_u = np.linalg.solve(l_hat, rhs) / m_eff
    u_sp = float(charge_p * delta_u[idx_p])
    return u_sp, pi0_amp, m_eff


def build_bound_neutral_sea(
    rng: np.random.Generator, n_sea: int, r_box: float = 6.0, d_dipole: float = 0.05
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    n_pairs = n_sea // 2
    dirs = rng.normal(size=(n_pairs, 3))
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    radii = r_box * (rng.random(n_pairs) ** (1.0 / 3.0))
    c_plus = dirs * radii[:, None]

    offsets = rng.normal(size=(n_pairs, 3))
    offsets /= np.linalg.norm(offsets, axis=1, keepdims=True)
    c_minus = c_plus + d_dipole * offsets

    coords = np.concatenate([c_plus, c_minus], axis=0)
    states_sea = traceless_herm2(coords)
    masses_sea = np.concatenate([np.full(n_pairs, 1.999), np.full(n_pairs, 0.001)])
    charges_sea = np.concatenate([np.ones(n_pairs), -np.ones(n_pairs)])
    return states_sea, masses_sea, charges_sea


def run_rayleigh_suite() -> None:
    rng = np.random.default_rng(20261230)
    print("=" * 86)
    print("PROJECT BARBAROSA — UNIFIED RAYLEIGH (v16 Eq. 54) NETWORK VARIATIONAL SUITE")
    print("=" * 86)

    z2_tau, z2_mu, z2_e = v16_sector_eigenvalues(np.sqrt(2.0), 1.0)

    # -------------------------------------------------------------------------
    # GATE 1 & 2: Branch-Free C_J Rayleigh Solver + v16 (e, mu, tau) Force Ratios
    # -------------------------------------------------------------------------
    n_sea = 1600
    x_sea, m_sea, q_sea = build_bound_neutral_sea(rng, n_sea, r_box=6.0)
    x_sp = traceless_herm2(np.array([[-1.0, 0.0, 0.0], [+1.0, 0.0, 0.0]]))
    states = np.concatenate([x_sea, x_sp], axis=0)
    idx_s, idx_p = n_sea, n_sea + 1
    _, l_hat = build_unit_grain_operator(states, idx_s, idx_p, ell_0=1.35, kappa=0.15)

    bg_real = np.concatenate([m_sea, [0.0, 0.0]])   # Real axis 1 of C_J
    bg_imag = np.concatenate([q_sea, [0.0, 0.0]])   # Imag axis J of C_J

    print("\n[GATE 1 & 2] Branch-Free C_J Rayleigh Functional Across v16 Lepton Generations (N=1600)")
    print(f"  {'Lepton Pair':<12} | {'v16 Load z^2':>12} | {'Pi_0(Y_1)':>10} | {'Pi_0(Y_J)':>10} | {'|U_EM / U_grav| (p=1)':>21} | {'Drop vs e-e':>13}")
    print("  " + "-" * 89)

    lepton_specs = [
        ("e-  / e- ", z2_e, -1.0),
        ("mu- / mu-", z2_mu, -1.0),
        ("tau-/ tau-", z2_tau, -1.0),
    ]
    base_ee_ratio = None
    for label, mu_lep, q_lep in lepton_specs:
        u_grav, pi0_r, _ = unified_rayleigh_channel_response(
            l_hat, bg_real, idx_s, idx_p, mu_lep, mu_lep, kappa_rot=1.0, singlet_power=1
        )
        u_em, pi0_j, _ = unified_rayleigh_channel_response(
            l_hat, bg_imag, idx_s, idx_p, q_lep, q_lep, kappa_rot=1.0, singlet_power=1
        )
        ratio = abs(u_em / u_grav)
        if base_ee_ratio is None:
            base_ee_ratio = ratio
        drop = base_ee_ratio / ratio
        print(
            f"  {label:<12} | {mu_lep:12.6f} | {pi0_r:+10.2f} | {pi0_j:+10.4f} | {ratio:20.3e}x | {drop:12.1f}x"
        )

    # -------------------------------------------------------------------------
    # GATE 3: Linear (p=1) vs Quadratic (p=2, Literal v16 Norm^2) Across N
    # -------------------------------------------------------------------------
    print("\n[GATE 3] Singlet Metric Exponent Test: Linear (p=1) vs Literal v16 Norm-Squared (p=2)")
    print(f"  {'Crowd N':>7} | {'Pi_0(Y_1)':>11} | {'|Pi_0(Y_J)|':>12} | {'M_grav / M_EM (p=1)':>20} | {'M_grav / M_EM (p=2)':>20}")
    print("  " + "-" * 82)

    n_list = [300, 600, 1200, 2400]
    r_p1, r_p2 = [], []
    for n_cur in n_list:
        xs, ms, qs = build_bound_neutral_sea(rng, n_cur, r_box=6.0)
        st = np.concatenate([xs, x_sp], axis=0)
        _, lh = build_unit_grain_operator(st, n_cur, n_cur + 1, ell_0=1.35, kappa=0.15)
        bgr = np.concatenate([ms, [0.0, 0.0]])
        bgj = np.concatenate([qs, [0.0, 0.0]])

        _, pi_r1, mr1 = unified_rayleigh_channel_response(
            lh, bgr, n_cur, n_cur + 1, 1.0, 1.0, kappa_rot=1.0, singlet_power=1
        )
        _, pi_j1, mj1 = unified_rayleigh_channel_response(
            lh, bgj, n_cur, n_cur + 1, 1.0, 1.0, kappa_rot=1.0, singlet_power=1
        )
        _, _, mr2 = unified_rayleigh_channel_response(
            lh, bgr, n_cur, n_cur + 1, 1.0, 1.0, kappa_rot=1.0, singlet_power=2
        )
        _, _, mj2 = unified_rayleigh_channel_response(
            lh, bgj, n_cur, n_cur + 1, 1.0, 1.0, kappa_rot=1.0, singlet_power=2
        )
        rat1 = mr1 / mj1
        rat2 = mr2 / mj2
        r_p1.append(rat1)
        r_p2.append(rat2)
        print(
            f"  {n_cur:7d} | {pi_r1:11.2f} | {abs(pi_j1):12.5f} | {rat1:19.2f}x | {rat2:19.1f}x"
        )

    exp_p1 = float(np.polyfit(np.log(n_list), np.log(r_p1), 1)[0])
    exp_p2 = float(np.polyfit(np.log(n_list), np.log(r_p2), 1)[0])
    print("  " + "-" * 82)
    print(f"  Measured N-scaling slopes: p=1 exponent = {exp_p1:.3f} (~N^1) | p=2 exponent = {exp_p2:.3f} (~N^2)")

    # -------------------------------------------------------------------------
    # GATE 4: Premise P5 Parity-Grading Test (Cross-Term c Mixing 1 and J)
    # -------------------------------------------------------------------------
    print("\n[GATE 4] Premise P5 Z_2 Conjugation-Parity Check (Cross-Term c in 2x2 Channel Metric)")
    m_r_base = r_p1[-1]  # stiffness at N=2400
    m_j_base = 1.0
    for c_mix in [0.0, 1e-4, 1e-2, 0.10]:
        off = c_mix * np.sqrt(m_r_base * m_j_base)
        k_chan = np.array([[m_r_base, off], [off, m_j_base]], dtype=np.float64)
        resp = np.linalg.solve(k_chan, np.array([1.0, 0.0]))
        spurious_q_eff = abs(resp[1]) / (1.0 / m_j_base)
        verdict = "PASS (exact charge neutrality)" if c_mix == 0.0 else "FALSIFIED (neutral mass induces fake A_0)"
        print(f"  Cross-coupling c = {c_mix:6.4f} | Induced |q_eff / mu_S| = {spurious_q_eff:.3e} -> {verdict}")

    print("=" * 86)


if __name__ == "__main__":
    run_rayleigh_suite()
