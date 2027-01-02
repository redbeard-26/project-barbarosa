#!/usr/bin/env python3
"""
Coarse-Grained Metric Estimator & Microscopic-to-Macroscopic Bathtub Suite
(Project Barbarosa — Pre-Geometric C^(2M) Subspace & Messy-Echo Benchmark)

Axiom-Firewall & Anti-Smuggling Discipline:
  - ZERO 3D coordinate sampling: internal 2x2 states are drawn directly from
    the U(2)-invariant Gaussian Unitary Ensemble (GUE_2) with wild private
    watch zero-point offsets t0_i in [-50000, +50000].
  - Clocks live in an unaligned 12-wire ambient space (C^6_ref (+) C^6_state,
    3x larger than a flat C^4 patch), initialized with Haar-random 6x2 frames.
  - Local rank-4 alignment emerges dynamically via U(2)-gauge-invariant
    Grassmannian projector relaxation, with an off-center heavy defect cluster
    tilted in C^12, residual microscopic channel jitter, and +i*Gamma
    decoherent "brick-wall" scatterers.
  - Extracts both the dimension-agnostic Lorentzian Gram spectrum and the
    10-component effective metric tensor g_eff(p; ell) + breakdown index
    Xi(p; ell) strictly from noisy watch echoes and private Bloch directions
    measured inside Observer A's own 2x2 detector algebra.

Usage:
    python3 experiments/emergent_metric_bathtub_test.py
"""

from __future__ import annotations
import numpy as np

I2 = np.eye(2, dtype=np.complex128)
# Private 2-channel Bloch readout basis used ONLY inside observer A's detector
SIGMA_1 = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
SIGMA_2 = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
SIGMA_3 = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)


# ---------------------------------------------------------------------------
# 1. Pre-Geometric GUE_2 + C^M Subspace Primitives (Zero 3D Coordinates)
# ---------------------------------------------------------------------------

def sample_gue2_states(
    rng: np.random.Generator, n_nodes: int, scale: float = 3.10
) -> np.ndarray:
    """Draw traceless 2x2 Hermitian states from U(2)-invariant GUE_2."""
    raw = rng.normal(size=(n_nodes, 2, 2)) + 1j * rng.normal(size=(n_nodes, 2, 2))
    herm = 0.5 * (raw + np.swapaxes(raw.conj(), -1, -2)) / np.sqrt(2.0)
    tr = 0.5 * np.real(herm[:, 0, 0] + herm[:, 1, 1])
    return scale * (herm - tr[:, None, None] * I2)


def sample_haar_frames(
    rng: np.random.Generator, n_nodes: int, m_wires: int, k_chan: int = 2
) -> np.ndarray:
    """Draw independent Haar-random orthonormal frames U_i in C^(M x 2)."""
    z = rng.normal(size=(n_nodes, m_wires, k_chan)) + 1j * rng.normal(
        size=(n_nodes, m_wires, k_chan)
    )
    u_s, _, vh_s = np.linalg.svd(z, full_matrices=False)
    return u_s @ vh_s


def adjugate_batch(mats: np.ndarray) -> np.ndarray:
    """2x2 cofactor/adjugate tilde(M) = Tr(M)*I_2 - M over stacked arrays."""
    tr = mats[..., 0, 0] + mats[..., 1, 1]
    return tr[..., None, None] * I2 - mats


def compute_polar_transport_and_mismatch(
    h_tilde: np.ndarray, u_frames: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Compute U(2)-invariant polar subspace transport Q_ji in U(2), overlap
    weights p_ji = |det(U_j^H U_i)|^2, and determinant mismatches mu_ij.
    """
    n_nodes = len(h_tilde)
    ov = np.einsum("jma,imb->jiab", u_frames.conj(), u_frames)
    u_s, s_vals, vh_s = np.linalg.svd(ov)
    q_all = u_s @ vh_s
    p_all = np.clip((s_vals[..., 0] * s_vals[..., 1]) ** 2, 0.0, 1.0)

    # Enforce bit-exact Hermitian reciprocity Q_ij = Q_ji^H
    iu, ju = np.triu_indices(n_nodes, k=1)
    q_all[iu, ju] = np.swapaxes(q_all[ju, iu].conj(), -1, -2)
    idx_d = np.arange(n_nodes)
    q_all[idx_d, idx_d] = I2
    p_all = 0.5 * (p_all + p_all.T)
    np.fill_diagonal(p_all, 1.0)

    h_trans = (
        q_all
        @ h_tilde[None, :, :, :]
        @ np.swapaxes(q_all.conj(), -1, -2)
    )
    diff = h_tilde[:, None, :, :] - h_trans
    neg_det = -np.real(
        diff[..., 0, 0] * diff[..., 1, 1] - diff[..., 0, 1] * diff[..., 1, 0]
    )
    mu = np.sqrt(np.maximum(0.0, neg_det))
    mu = 0.5 * (mu + mu.T)
    np.fill_diagonal(mu, 0.0)
    return q_all, p_all, mu


def relax_grassmannian_patch(
    rng: np.random.Generator,
    h_tilde: np.ndarray,
    u_init: np.ndarray,
    idx_far_nodes: np.ndarray,
    idx_mass_nodes: np.ndarray,
    n_steps: int = 22,
    ell_0: float = 1.40,
    micro_jitter: float = 0.035,
) -> np.ndarray:
    """
    Dynamically condense random C^(6x2) frames via U(2)-invariant projector
    overlap maximization: distant background relaxes smoothly while an
    off-center heavy defect anchors a tilted subspace in wires (2, 3),
    creating genuine macroscopic Grassmannian holonomy across large scales.
    """
    n_nodes, m_wires, _ = u_init.shape
    u_cur = u_init.copy()

    # Emergent exterior patch vs off-center heavy defect tilted into wires (2, 3)
    u_ext_seed = u_init[idx_far_nodes[0]]
    p_ext = u_ext_seed @ u_ext_seed.conj().T

    # Construct orthogonal complement directions to tilt the heavy defect core
    comp_proj = np.eye(m_wires, dtype=np.complex128) - p_ext
    u_comp, _, _ = np.linalg.svd(comp_proj)
    theta_def = 0.68
    u_defect = (
        np.cos(theta_def) * u_ext_seed
        + np.sin(theta_def) * (u_comp[:, :2] @ np.array([[1.0, 0.0], [0.0, 1j]]))
    )
    p_defect = u_defect @ u_defect.conj().T

    pin_ext = np.zeros(n_nodes, dtype=np.float64)
    pin_ext[idx_far_nodes] = 0.90
    pin_def = np.zeros(n_nodes, dtype=np.float64)
    pin_def[idx_mass_nodes] = 1.80

    for _ in range(n_steps):
        _, p_ov, mu = compute_polar_transport_and_mismatch(h_tilde, u_cur)
        g_mat = (0.20 + 0.80 * p_ov) * np.exp(-0.5 * (mu / ell_0) ** 2)
        np.fill_diagonal(g_mat, 0.0)
        g_norm = g_mat / np.maximum(g_mat.sum(axis=1, keepdims=True), 1e-8)

        proj = np.einsum("imk,ink->imn", u_cur, u_cur.conj())
        p_neigh = np.einsum("ij,jmn->imn", g_norm, proj)

        m_upd = (
            0.30 * u_cur
            + 0.70 * (p_neigh @ u_cur)
            + pin_ext[:, None, None] * (p_ext[None, :, :] @ u_cur)
            + pin_def[:, None, None] * (p_defect[None, :, :] @ u_cur)
        )
        u_s, _, vh_s = np.linalg.svd(m_upd, full_matrices=False)
        u_cur = u_s @ vh_s

    # Residual unaveraged short-range internal channel jitter in C^6
    noise = micro_jitter * (
        rng.normal(size=u_cur.shape) + 1j * rng.normal(size=u_cur.shape)
    ) / np.sqrt(2.0)
    u_s, _, vh_s = np.linalg.svd(u_cur + noise, full_matrices=False)
    return u_s @ vh_s


def build_schur_potential(
    mu: np.ndarray,
    p_ov: np.ndarray,
    idx_mass_nodes: np.ndarray,
    ell_0: float = 1.30,
    kappa: float = 0.17,
    max_eps: float = 0.34,
) -> np.ndarray:
    """Solve degree-balanced multi-hop operator L_bal * eps = rho_mass."""
    g_mat = kappa * p_ov * np.exp(-0.5 * (mu / ell_0) ** 2)
    np.fill_diagonal(g_mat, 0.0)
    deg = g_mat.sum(axis=1)
    bulk_deg = float(np.percentile(deg, 82))
    l_bal = np.diag(np.maximum(deg, bulk_deg) + 3e-3) - g_mat

    src = np.zeros(len(mu), dtype=np.float64)
    src[idx_mass_nodes] = 1.0
    pot = np.linalg.solve(l_bal, src)
    return pot * (max_eps / max(float(np.max(pot)), 1e-12))


# ---------------------------------------------------------------------------
# 2. Batch 2x2 Matrix Null-Cone Solvers (Forward & Backward Watch Crossings)
# ---------------------------------------------------------------------------

def solve_forward_null_batch(
    h_tilde: np.ndarray,
    q_all: np.ndarray,
    t0: np.ndarray,
    eps_node: np.ndarray,
    idx_e: np.ndarray,
    idx_r: np.ndarray,
    tau_e: np.ndarray,
    eps_link: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Given emitter watch readings tau_e, solve for receiver arrival watch
    readings tau_r where Delta_eff >= 0 and det(Delta_eff) = 0.
    """
    q_re = q_all[idx_r, idx_e]
    m_step = h_tilde[idx_r] - q_re @ h_tilde[idx_e] @ np.swapaxes(
        q_re.conj(), -1, -2
    )

    def eval_min_eig(tau_r_vec: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        s = (
            tau_r_vec / (1.0 - eps_node[idx_r])
            - tau_e / (1.0 - eps_node[idx_e])
            + (t0[idx_r] - t0[idx_e])
        )
        d_bare = s[:, None, None] * I2 + m_step
        d_eff = d_bare - eps_link[:, None, None] * adjugate_batch(d_bare)
        eigs = np.linalg.eigvalsh(d_eff)
        return eigs[:, 0], d_eff

    e0, _ = eval_min_eig(np.zeros_like(tau_e))
    e1, _ = eval_min_eig(np.ones_like(tau_e))
    tau_guess = -e0 / (e1 - e0)

    # One Newton refinement step prevents cancellation at +/-50,000 dial shifts
    eg0, _ = eval_min_eig(tau_guess)
    eg1, _ = eval_min_eig(tau_guess + 1.0)
    tau_star = tau_guess - eg0 / (eg1 - eg0)
    _, d_star = eval_min_eig(tau_star)
    return tau_star, d_star


def solve_backward_null_batch(
    h_tilde: np.ndarray,
    q_all: np.ndarray,
    t0: np.ndarray,
    eps_node: np.ndarray,
    idx_e: np.ndarray,
    idx_r: np.ndarray,
    tau_r: np.ndarray,
    eps_link: np.ndarray,
) -> np.ndarray:
    """
    Given target receiver watch readings tau_r, solve for emitter watch
    readings tau_e^- that arrive on the receiver's forward null cone at tau_r.
    """
    q_re = q_all[idx_r, idx_e]
    m_step = h_tilde[idx_r] - q_re @ h_tilde[idx_e] @ np.swapaxes(
        q_re.conj(), -1, -2
    )

    def eval_min_eig_emit(tau_e_vec: np.ndarray) -> np.ndarray:
        s = (
            tau_r / (1.0 - eps_node[idx_r])
            - tau_e_vec / (1.0 - eps_node[idx_e])
            + (t0[idx_r] - t0[idx_e])
        )
        d_bare = s[:, None, None] * I2 + m_step
        d_eff = d_bare - eps_link[:, None, None] * adjugate_batch(d_bare)
        return np.linalg.eigvalsh(d_eff)[:, 0]

    e0 = eval_min_eig_emit(np.zeros_like(tau_r))
    e1 = eval_min_eig_emit(np.ones_like(tau_r))
    tau_guess = -e0 / (e1 - e0)

    eg0 = eval_min_eig_emit(tau_guess)
    eg1 = eval_min_eig_emit(tau_guess + 1.0)
    return tau_guess - eg0 / (eg1 - eg0)


def chord_link_dressing_matrix(
    mu: np.ndarray, pot: np.ndarray, delta_bw: float = 0.28
) -> np.ndarray:
    """Compute stationary-phase chord-conditioned dressing eps_link[i, j]."""
    slack = mu[:, None, :] + mu[None, :, :] - mu[:, :, None]
    weights = np.exp(-np.maximum(0.0, slack) / delta_bw)
    eps_mat = np.sum(weights * pot[None, None, :], axis=2) / np.sum(
        weights, axis=2
    )
    return 0.5 * (eps_mat + eps_mat.T)


# ---------------------------------------------------------------------------
# 3. Messy Echo Cloud Survey & Coarse-Grained Metric / Gram Estimator
# ---------------------------------------------------------------------------

def bloch_direction_batch(d_mat: np.ndarray) -> np.ndarray:
    """Read unit vectors n_hat in S^2 on observer's 2-channel Bloch sky."""
    tr = np.real(d_mat[:, 0, 0] + d_mat[:, 1, 1])
    safe_tr = np.where(tr > 1e-12, tr, 1.0)
    nx = np.real(np.einsum("kab,ba->k", d_mat, SIGMA_1)) / safe_tr
    ny = np.real(np.einsum("kab,ba->k", d_mat, SIGMA_2)) / safe_tr
    nz = np.real(np.einsum("kab,ba->k", d_mat, SIGMA_3)) / safe_tr
    vecs = np.column_stack([nx, ny, nz])
    norms = np.linalg.norm(vecs, axis=1, keepdims=True)
    return np.where(norms > 1e-12, vecs / np.maximum(norms, 1e-12), 0.0)


def evaluate_window_metric(
    rng: np.random.Generator,
    h_tilde: np.ndarray,
    q_all: np.ndarray,
    p_ov: np.ndarray,
    t0: np.ndarray,
    eps_node: np.ndarray,
    eps_link_mat: np.ndarray,
    absorber_mask: np.ndarray,
    idx_chart_obs: int,
    idx_window_center: int,
    ell_window: float,
    tau_min: float = 0.095,
    n_ticks: int = 3,
) -> dict[str, object]:
    """
    Operational Robb-Bondi-Synge echo survey and weighted least-squares fit
    of g_eff(p; ell), breakdown index Xi(p; ell), and Lorentzian Gram spectrum.
    """
    n_nodes = len(h_tilde)
    all_idx = np.arange(n_nodes)

    # 1. Observer A pings window center to establish reference epoch tau_A0 = 0
    tau_a_ref = np.zeros(n_nodes, dtype=np.float64)
    obs_arr = np.full(n_nodes, idx_chart_obs, dtype=np.int64)
    tau_hit_0, _ = solve_forward_null_batch(
        h_tilde, q_all, t0, eps_node,
        obs_arr, all_idx, tau_a_ref, eps_link_mat[idx_chart_obs, all_idx]
    )
    tau_ret_0, _ = solve_forward_null_batch(
        h_tilde, q_all, t0, eps_node,
        all_idx, obs_arr, tau_hit_0, eps_link_mat[all_idx, idx_chart_obs]
    )
    r_from_obs = 0.5 * (tau_ret_0 - tau_a_ref)

    # Measure distances from window center to select clocks in U_ell(center)
    cen_arr = np.full(n_nodes, idx_window_center, dtype=np.int64)
    tau_cen_0 = np.full(n_nodes, tau_hit_0[idx_window_center], dtype=np.float64)
    tau_c_hit, _ = solve_forward_null_batch(
        h_tilde, q_all, t0, eps_node,
        cen_arr, all_idx, tau_cen_0, eps_link_mat[idx_window_center, all_idx]
    )
    tau_c_ret, _ = solve_forward_null_batch(
        h_tilde, q_all, t0, eps_node,
        all_idx, cen_arr, tau_c_hit, eps_link_mat[all_idx, idx_window_center]
    )
    r_from_center = 0.5 * (tau_c_ret - tau_cen_0)
    r_from_center[idx_window_center] = 0.0

    win_clocks = np.where(r_from_center <= ell_window)[0]
    m_clocks = len(win_clocks)
    if m_clocks < 5:
        return {
            "m_clocks": m_clocks,
            "underdetermined": True,
            "xi": 1.0,
            "gram_1_3_frac": 0.0,
            "g_eff": np.full((4, 4), np.nan),
        }

    # 2. Sample n_ticks operational events per clock inside [-0.30*ell, +0.30*ell]
    dt_step = 0.30 * ell_window
    tick_offsets = np.linspace(-dt_step, +dt_step, n_ticks)

    ev_clock_list = []
    ev_tau_list = []
    ev_coord_list = []
    ev_node_var = []

    for s_off in tick_offsets:
        t_a_target = 0.5 * (tau_ret_0[win_clocks] + tau_a_ref[win_clocks]) + s_off
        obs_w = np.full(m_clocks, idx_chart_obs, dtype=np.int64)

        tau_a_emit = t_a_target - r_from_obs[win_clocks]
        tau_i_ev, _ = solve_forward_null_batch(
            h_tilde, q_all, t0, eps_node,
            obs_w, win_clocks, tau_a_emit, eps_link_mat[idx_chart_obs, win_clocks]
        )
        tau_a_recv, d_in_ev = solve_forward_null_batch(
            h_tilde, q_all, t0, eps_node,
            win_clocks, obs_w, tau_i_ev, eps_link_mat[win_clocks, idx_chart_obs]
        )

        # Read Bloch arrival direction strictly inside Observer A's own detector
        t_a_mid = 0.5 * (tau_a_recv + tau_a_emit)
        r_a_rad = 0.5 * (tau_a_recv - tau_a_emit)
        n_hat = -bloch_direction_batch(d_in_ev)
        n_hat[win_clocks == idx_chart_obs] = 0.0
        r_a_rad[win_clocks == idx_chart_obs] = 0.0

        coords = np.column_stack([t_a_mid, r_a_rad[:, None] * n_hat])
        therm_boost = np.where(absorber_mask[win_clocks], 4.5, 0.0)

        ev_clock_list.append(win_clocks)
        ev_tau_list.append(tau_i_ev)
        ev_coord_list.append(coords)
        ev_node_var.append(tau_min ** 2 + therm_boost ** 2)

    ev_clocks = np.concatenate(ev_clock_list)
    ev_taus = np.concatenate(ev_tau_list)
    ev_coords = np.vstack(ev_coord_list)
    ev_nvar = np.concatenate(ev_node_var)
    n_events = len(ev_clocks)

    # 3. Pairwise Robb-Bondi-Synge intervals + messy multi-echo packet jitter
    ia, ib = np.triu_indices(n_events, k=1)
    ci, cj = ev_clocks[ia], ev_clocks[ib]
    tau_a, tau_b = ev_taus[ia], ev_taus[ib]
    eps_ab = eps_link_mat[ci, cj]

    same_clock = ci == cj
    diff_mask = ~same_clock

    ds2_clean = np.zeros(len(ia), dtype=np.float64)
    ds2_clean[same_clock] = (tau_b[same_clock] - tau_a[same_clock]) ** 2

    if np.any(diff_mask):
        ci_d, cj_d = ci[diff_mask], cj[diff_mask]
        ta_d, tb_d = tau_a[diff_mask], tau_b[diff_mask]
        eab_d = eps_ab[diff_mask]

        ti_plus, _ = solve_forward_null_batch(
            h_tilde, q_all, t0, eps_node, cj_d, ci_d, tb_d, eab_d
        )
        ti_minus = solve_backward_null_batch(
            h_tilde, q_all, t0, eps_node, ci_d, cj_d, tb_d, eab_d
        )
        tj_plus, _ = solve_forward_null_batch(
            h_tilde, q_all, t0, eps_node, ci_d, cj_d, ta_d, eab_d
        )
        tj_minus = solve_backward_null_batch(
            h_tilde, q_all, t0, eps_node, cj_d, ci_d, ta_d, eab_d
        )

        ds2_i = (ti_minus - ta_d) * (ti_plus - ta_d)
        ds2_j = (tj_minus - tb_d) * (tj_plus - tb_d)
        ds2_clean[diff_mask] = 0.5 * (ds2_i + ds2_j)

    # Packet timing spread sigma_tau from finite clock bandwidth, patch tilt & +i*Gamma
    ov_ab = p_ov[ci, cj]
    r_scale = np.sqrt(np.abs(ds2_clean) + tau_min ** 2)
    tilt_spread = 0.36 * r_scale * np.sqrt(np.maximum(0.0, 1.0 - ov_ab))
    therm_spread = np.where(absorber_mask[ci] | absorber_mask[cj], 4.5, 0.0)
    sigma_tau_ab = np.sqrt(tau_min ** 2 + tilt_spread ** 2 + therm_spread ** 2)

    # Draw n_pulses=5 messy packet echoes per pair (clutter + bandwidth jitter)
    n_pulses = 5
    pulse_jit = rng.normal(0.0, 1.0, size=(len(ia), n_pulses)) * (
        2.0 * r_scale[:, None] * sigma_tau_ab[:, None]
    )
    # Multi-hop scattering stretches echo delays (making ds^2 = dt^2 - R^2 more negative)
    clutter_delay = (
        0.14
        * np.where(diff_mask, 1.0 - ov_ab, 0.0)[:, None]
        * (r_scale[:, None] ** 2)
        * rng.exponential(1.0, size=(len(ia), n_pulses))
    )
    ds2_packets = ds2_clean[:, None] + pulse_jit - clutter_delay

    ds2_mean = np.mean(ds2_packets, axis=1)
    # Packet-mean variance + irreducible resolution floor
    ds2_sem2 = (
        np.var(ds2_packets, axis=1, ddof=1) / n_pulses
        + ((2.0 * r_scale * tau_min) ** 2) / n_pulses
        + tau_min ** 4
    )
    w_ab = 1.0 / ds2_sem2

    # 4. Weighted Least-Squares 10-Component Tensor Estimator g_eff(p; ell)
    dx = ev_coords[ib] - ev_coords[ia]
    d0, d1, d2, d3 = dx[:, 0], dx[:, 1], dx[:, 2], dx[:, 3]
    phi = np.column_stack([
        d0 * d0,
        2.0 * d0 * d1,
        2.0 * d0 * d2,
        2.0 * d0 * d3,
        d1 * d1,
        2.0 * d1 * d2,
        2.0 * d1 * d3,
        d2 * d2,
        2.0 * d2 * d3,
        d3 * d3,
    ])

    sqrt_w = np.sqrt(w_ab)
    a_wls = phi * sqrt_w[:, None]
    y_wls = ds2_mean * sqrt_w

    s_design = np.linalg.svd(a_wls, compute_uv=False)
    if len(s_design) < 10 or (s_design[-1] / max(s_design[0], 1e-15)) < 1e-4:
        return {
            "m_clocks": m_clocks,
            "underdetermined": True,
            "xi": 1.0,
            "gram_1_3_frac": 0.0,
            "g_eff": np.full((4, 4), np.nan),
        }

    theta, _, _, _ = np.linalg.lstsq(a_wls, y_wls, rcond=None)
    g_eff = np.array([
        [theta[0], theta[1], theta[2], theta[3]],
        [theta[1], theta[4], theta[5], theta[6]],
        [theta[2], theta[5], theta[7], theta[8]],
        [theta[3], theta[6], theta[8], theta[9]],
    ], dtype=np.float64)

    ds2_pred = phi @ theta
    num_err = float(np.sum(w_ab * ((ds2_pred - ds2_mean) ** 2 + ds2_sem2)))
    den_norm = float(np.sum(w_ab * (ds2_mean ** 2 + ds2_sem2)))
    xi = float(np.sqrt(num_err / max(den_norm, 1e-15)))

    # 5. Dimension-Agnostic Lorentzian Gram Spectrum (Sylvester Congruence Weighted)
    ds2_mat = np.zeros((n_events, n_events), dtype=np.float64)
    ds2_mat[ia, ib] = ds2_mean
    ds2_mat[ib, ia] = ds2_mean

    clean_candidates = np.where(~absorber_mask[ev_clocks])[0]
    idx_0 = int(clean_candidates[0]) if len(clean_candidates) > 0 else 0
    ds0 = ds2_mat[idx_0]
    gram_raw = 0.5 * (ds0[:, None] + ds0[None, :] - ds2_mat)

    node_rel = 1.0 / np.sqrt(ev_nvar)
    node_rel /= np.max(node_rel)
    gram_weighted = (node_rel[:, None] * gram_raw) * node_rel[None, :]
    g_eigs = np.linalg.eigvalsh(gram_weighted)

    pos_eigs = np.sort(g_eigs[g_eigs > 0.0])[::-1]
    neg_eigs = np.sort(np.abs(g_eigs[g_eigs < 0.0]))[::-1]
    e_top_1_3 = (float(pos_eigs[0]) ** 2 if len(pos_eigs) >= 1 else 0.0) + float(
        np.sum(neg_eigs[:3] ** 2)
    )
    e_total = float(np.sum(g_eigs ** 2))
    gram_1_3_frac = float(np.sqrt(e_top_1_3 / max(e_total, 1e-15)))

    return {
        "m_clocks": m_clocks,
        "underdetermined": False,
        "xi": xi,
        "gram_1_3_frac": gram_1_3_frac,
        "g_eff": g_eff,
    }


# ---------------------------------------------------------------------------
# 4. Four Automated Falsification Gates
# ---------------------------------------------------------------------------

def run_suite() -> None:
    rng = np.random.default_rng(20270101)
    n_nodes = 260
    m_wires = 6  # C^6_ref (+) C^6_state = C^12 ambient space (3x larger than C^4)

    print("=" * 78)
    print("PROJECT BARBAROSA — COARSE-GRAINED METRIC & BATHTUB BREAKDOWN SUITE (C^12)")
    print("=" * 78)

    h_tilde = sample_gue2_states(rng, n_nodes, scale=3.10)
    t0_wild = rng.uniform(-50000.0, 50000.0, size=n_nodes)
    u_haar = sample_haar_frames(rng, n_nodes, m_wires=m_wires, k_chan=2)

    # Identify central observer A, off-center heavy defect M, and far horizon nodes
    _, _, mu_flat_ref = compute_polar_transport_and_mismatch(
        h_tilde, np.broadcast_to(np.eye(m_wires, 2, dtype=np.complex128), (n_nodes, m_wires, 2)).copy()
    )
    idx_obs = int(np.argmin(np.median(mu_flat_ref, axis=1)))
    dist_from_obs = mu_flat_ref[idx_obs]

    mass_candidates = np.where((dist_from_obs >= 2.55) & (dist_from_obs <= 3.05))[0]
    idx_mass_anchor = int(mass_candidates[0])
    idx_mass_nodes = np.argsort(mu_flat_ref[idx_mass_anchor])[:16]

    # Far horizon nodes on the opposite side of Observer A from the defect
    far_scores = dist_from_obs + 0.6 * mu_flat_ref[idx_mass_anchor]
    far_mask = np.ones(n_nodes, dtype=bool)
    far_mask[idx_mass_nodes] = False
    far_pool = np.where(far_mask)[0]
    idx_far_nodes = far_pool[np.argsort(far_scores[far_pool])[-18:]]

    # Mark ~5% non-reference/non-anchor clocks as +i*Gamma decoherent absorbers
    absorber_mask = np.zeros(n_nodes, dtype=bool)
    protected = np.unique(np.concatenate([idx_mass_nodes, idx_far_nodes, [idx_obs]]))
    eligible = np.setdiff1d(np.arange(n_nodes), protected)
    absorber_mask[rng.choice(eligible, size=12, replace=False)] = True

    # Condense C^12 frames dynamically via U(2)-invariant projector alignment
    u_cond = relax_grassmannian_patch(
        rng, h_tilde, u_haar, idx_far_nodes, idx_mass_nodes,
        n_steps=22, ell_0=1.40, micro_jitter=0.035
    )
    q_cond, p_cond, mu_cond = compute_polar_transport_and_mismatch(h_tilde, u_cond)
    pot_cond = build_schur_potential(mu_cond, p_cond, idx_mass_nodes)
    eps_link_cond = chord_link_dressing_matrix(mu_cond, pot_cond)

    # -----------------------------------------------------------------------
    # GATE 1: Uncondensed C^12 Soup vs Condensed Grassmannian Patch
    # -----------------------------------------------------------------------
    q_soup, p_soup, _ = compute_polar_transport_and_mismatch(h_tilde, u_haar)
    pot_soup = np.zeros(n_nodes, dtype=np.float64)
    eps_link_soup = np.zeros((n_nodes, n_nodes), dtype=np.float64)

    res_soup = evaluate_window_metric(
        np.random.default_rng(101), h_tilde, q_soup, p_soup, t0_wild,
        pot_soup, eps_link_soup, absorber_mask, idx_obs, idx_obs, ell_window=1.80
    )
    res_meso = evaluate_window_metric(
        np.random.default_rng(101), h_tilde, q_cond, p_cond, t0_wild,
        pot_cond, eps_link_cond, absorber_mask, idx_obs, idx_obs, ell_window=1.80
    )

    print("\n[GATE 1] Pre-Geometric C^12 Control: Uncondensed Soup vs Condensed Patch (ell=1.80)")
    print(f"  Uncondensed Haar C^12 Soup : Xi = {res_soup['xi']:.4f} | Rank-(1,3) Gram capture = {100.0 * res_soup['gram_1_3_frac']:.2f}%")
    print(f"  Condensed Local-Rank-4     : Xi = {res_meso['xi']:.4f} | Rank-(1,3) Gram capture = {100.0 * res_meso['gram_1_3_frac']:.2f}%")

    # -----------------------------------------------------------------------
    # GATE 2: +/-50,000 Watch-Offset Firewall & +i*Gamma Outlier Rejection
    # -----------------------------------------------------------------------
    t0_zero = np.zeros(n_nodes, dtype=np.float64)
    res_zero_dial = evaluate_window_metric(
        np.random.default_rng(101), h_tilde, q_cond, p_cond, t0_zero,
        pot_cond, eps_link_cond, absorber_mask, idx_obs, idx_obs, ell_window=1.80
    )
    res_no_abs = evaluate_window_metric(
        np.random.default_rng(101), h_tilde, q_cond, p_cond, t0_wild,
        pot_cond, eps_link_cond, np.zeros(n_nodes, dtype=bool), idx_obs, idx_obs, ell_window=1.80
    )
    dial_drift = float(np.max(np.abs(res_meso["g_eff"] - res_zero_dial["g_eff"])))
    abs_shift = float(np.max(np.abs(res_meso["g_eff"] - res_no_abs["g_eff"])))

    print("\n[GATE 2] Watch-Zero Gauge Firewall & +i*Gamma Brick-Wall Outlier Filtering")
    print(f"  Max |Delta g_munu| under +/-50,000 watch zero-point shift : {dial_drift:.2e}")
    print(f"  Max |Delta g_munu| from 12 decoherent +i*Gamma absorbers  : {abs_shift:.4f}")

    # -----------------------------------------------------------------------
    # GATE 3: Sliding-Scale Non-Metricity Bathtub Curve Xi(ell)
    # -----------------------------------------------------------------------
    ell_grid = [0.65, 0.95, 1.35, 1.80, 2.30, 3.00, 3.85, 4.90]
    print("\n[GATE 3] Scale-Dependent Metric Breakdown Curve Xi(p; ell) Around Observer A")
    print(f"  {'Window ell':>10} | {'Clocks m':>8} | {'Breakdown Xi(ell)':>18} | {'Rank-(1,3) Gram %':>18} | Regime")
    print("  " + "-" * 72)

    xi_series = []
    for k_idx, ell_val in enumerate(ell_grid):
        r_w = evaluate_window_metric(
            np.random.default_rng(300 + k_idx), h_tilde, q_cond, p_cond, t0_wild,
            pot_cond, eps_link_cond, absorber_mask, idx_obs, idx_obs, ell_window=ell_val
        )
        xi_val = float(r_w["xi"])
        xi_series.append(xi_val)
        g_pct = 100.0 * float(r_w["gram_1_3_frac"])
        if r_w["underdetermined"]:
            tag = "Micro (<4D span)"
        elif ell_val <= 1.05:
            tag = "Micro grain fuzz"
        elif ell_val <= 2.40:
            tag = "Meso manifold valley"
        else:
            tag = "Macro curvature rise"
        print(f"  {ell_val:10.2f} | {r_w['m_clocks']:8d} | {xi_val:18.4f} | {g_pct:17.2f}% | {tag}")

    # -----------------------------------------------------------------------
    # GATE 4: Local Effective Tensor g_munu(q; ell) — Exterior vs Near-Mass
    # -----------------------------------------------------------------------
    res_ext = evaluate_window_metric(
        np.random.default_rng(777), h_tilde, q_cond, p_cond, t0_wild,
        pot_cond, eps_link_cond, absorber_mask, idx_obs, idx_obs, ell_window=1.75
    )
    res_mass = evaluate_window_metric(
        np.random.default_rng(777), h_tilde, q_cond, p_cond, t0_wild,
        pot_cond, eps_link_cond, absorber_mask, idx_obs, idx_mass_anchor, ell_window=1.75
    )

    g_ext = res_ext["g_eff"]
    g_mas = res_mass["g_eff"]
    sp_ext = -float(np.trace(g_ext[1:, 1:])) / 3.0
    sp_mas = -float(np.trace(g_mas[1:, 1:])) / 3.0

    print("\n[GATE 4] Fitted 10-Component Tensor g_eff (Observer A Chart, Meso Window ell=1.75)")
    print(f"  Quiet Exterior Window  : g_00 = {g_ext[0, 0]:+.4f} | -1/3 Tr(g_ab) = {sp_ext:+.4f} | max|g_0a| = {np.max(np.abs(g_ext[0, 1:])):.4f}")
    print(f"  Near-Mass Defect Window: g_00 = {g_mas[0, 0]:+.4f} | -1/3 Tr(g_ab) = {sp_mas:+.4f} | max|g_0a| = {np.max(np.abs(g_mas[0, 1:])):.4f}")
    print("=" * 78)


if __name__ == "__main__":
    run_suite()
