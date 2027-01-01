#!/usr/bin/env python3
"""
Multi-Scale Scaling Sweep for Project Barbarosa's Emergent Metric Bathtub Suite
(Pre-Geometric C^(2M) Subspace, Quiet Exterior vs. Near-Mass Defect, Stronger-Mass Test)

Preserves all three canonical patches from `experiments/emergent_metric_bathtub_test.py`:
  1. Observer-locality patch: `n_hat = -bloch_direction_batch(d_in_ev)` (reads arrival
     vector strictly inside Observer A's detector rather than emitter frame).
  2. `(N, M, M)` projector fix in `relax_grassmannian_patch`:
     `proj = np.einsum("ima,ina->imn", u_cur, u_cur.conj())`.
  3. Clean `chord_link_dressing_matrix`: stationary-phase chord-conditioned dressing
     with row-chunked evaluation (mathematically identical, O(chunk * N^2) RAM so
     N >= 500–1000 never OOMs).

Axiom-Firewall & Honesty Discipline:
  - ZERO 3D coordinate sampling: internal 2x2 states drawn from U(2)-invariant GUE_2
    with wild watch zero-point shifts t0_i in [-50000, +50000].
  - At large window clock counts m, pairwise Robb-Bondi-Synge intervals are
    deterministically subsampled at `max_pairs = 45_000` (and Gram matrix capped at
    `max_gram_events = 360`) with every cap explicitly logged in stdout and JSON.
  - Reports honestly whether a genuine interior minimum (U-shape) emerges in Xi(ell),
    stays monotonically decreasing/flat, or only emerges under boosted defect dressing.

Usage:
    python3 experiments/emergent_metric_scaling_sweep.py
"""

from __future__ import annotations

import json
import os
import time
from typing import Any

import numpy as np

I2 = np.eye(2, dtype=np.complex128)
SIGMA_1 = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
SIGMA_2 = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
SIGMA_3 = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)


# ---------------------------------------------------------------------------
# 1. Pre-Geometric GUE_2 + C^M Subspace Primitives (Exact Patched Baseline)
# ---------------------------------------------------------------------------

def sample_gue2_states(
    rng: np.random.Generator, n_nodes: int, scale: float = 2.15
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
    """Compute U(2)-invariant polar transport Q_ji, overlaps p_ji, mismatches mu_ij."""
    n_nodes = len(h_tilde)
    ov = np.einsum("jma,imb->jiab", u_frames.conj(), u_frames)
    u_s, s_vals, vh_s = np.linalg.svd(ov)
    q_all = u_s @ vh_s
    p_all = np.clip((s_vals[..., 0] * s_vals[..., 1]) ** 2, 0.0, 1.0)

    # Bit-exact Hermitian reciprocity Q_ij = Q_ji^H
    iu, ju = np.triu_indices(n_nodes, k=1)
    q_all[iu, ju] = np.swapaxes(q_all[ju, iu].conj(), -1, -2)
    idx_d = np.arange(n_nodes)
    q_all[idx_d, idx_d] = I2
    p_all = 0.5 * (p_all + p_all.T)
    np.fill_diagonal(p_all, 1.0)

    h_trans = q_all @ h_tilde[None, :, :, :] @ np.swapaxes(q_all.conj(), -1, -2)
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
    idx_mass_nodes: np.ndarray,
    n_steps: int = 24,
    ell_0: float = 1.65,
    micro_jitter: float = 0.045,
    theta_def: float = 0.52,
    pin_strength: float = 1.75,
) -> np.ndarray:
    """
    Dynamically condense random C^(6x2) frames via U(2)-invariant projector
    overlap maximization, keeping the exact (N, M, M) projector fix.
    """
    n_nodes, m_wires, _ = u_init.shape
    u_cur = u_init.copy()

    u_defect = np.zeros((m_wires, 2), dtype=np.complex128)
    u_defect[0, 0] = np.cos(theta_def)
    u_defect[2, 0] = np.sin(theta_def)
    u_defect[1, 1] = np.cos(theta_def)
    u_defect[3, 1] = 1j * np.sin(theta_def)
    p_defect = u_defect @ u_defect.conj().T

    pin_weight = np.zeros(n_nodes, dtype=np.float64)
    pin_weight[idx_mass_nodes] = pin_strength

    for _ in range(n_steps):
        _, p_ov, mu = compute_polar_transport_and_mismatch(h_tilde, u_cur)
        g_mat = (0.25 + 0.75 * p_ov) * np.exp(-0.5 * (mu / ell_0) ** 2)
        np.fill_diagonal(g_mat, 0.0)
        g_norm = g_mat / np.maximum(g_mat.sum(axis=1, keepdims=True), 1e-8)

        # Exact (N, M, M) projector fix
        proj = np.einsum("ima,ina->imn", u_cur, u_cur.conj())
        p_neigh = np.einsum("ij,jmn->imn", g_norm, proj)

        m_upd = (
            0.35 * u_cur
            + 0.65 * np.einsum("imn,ink->imk", p_neigh, u_cur)
            + pin_weight[:, None, None] * (p_defect[None, :, :] @ u_cur)
        )
        u_s, _, vh_s = np.linalg.svd(m_upd, full_matrices=False)
        u_cur = u_s @ vh_s

    noise = micro_jitter * (
        rng.normal(size=u_cur.shape) + 1j * rng.normal(size=u_cur.shape)
    ) / np.sqrt(2.0)
    noise[:, :2, :] = 0.0
    u_s, _, vh_s = np.linalg.svd(u_cur + noise, full_matrices=False)
    return u_s @ vh_s


def build_schur_potential(
    mu: np.ndarray,
    p_ov: np.ndarray,
    idx_mass_nodes: np.ndarray,
    ell_0: float = 1.55,
    kappa: float = 0.16,
    max_eps: float = 0.21,
) -> np.ndarray:
    """Solve degree-balanced multi-hop operator L_bal * eps = rho_mass."""
    g_mat = kappa * p_ov * np.exp(-0.5 * (mu / ell_0) ** 2)
    np.fill_diagonal(g_mat, 0.0)
    deg = g_mat.sum(axis=1)
    bulk_deg = float(np.percentile(deg, 82))
    l_bal = np.diag(np.maximum(deg, bulk_deg) + 2e-3) - g_mat

    src = np.zeros(len(mu), dtype=np.float64)
    src[idx_mass_nodes] = 1.0
    pot = np.linalg.solve(l_bal, src)
    pot = pot * (max_eps / max(float(np.max(pot)), 1e-12))
    return pot


def chord_link_dressing_matrix(
    mu: np.ndarray, pot: np.ndarray, delta_bw: float = 0.35, chunk_size: int = 32
) -> np.ndarray:
    """
    Compute stationary-phase chord-conditioned dressing eps_link[i, j].
    Mathematically identical to the full (N, N, N) formula, evaluated in
    row chunks to avoid O(N^3) RAM blow-up at N >= 500.
    """
    n_nodes = len(mu)
    eps_mat = np.empty((n_nodes, n_nodes), dtype=np.float64)
    for i0 in range(0, n_nodes, chunk_size):
        i1 = min(i0 + chunk_size, n_nodes)
        slack = mu[i0:i1, None, :] + mu[None, :, :] - mu[i0:i1, :, None]
        weights = np.exp(-np.maximum(0.0, slack) / delta_bw)
        num = np.tensordot(weights, pot, axes=([2], [0]))
        den = np.sum(weights, axis=2)
        eps_mat[i0:i1, :] = num / den
    return 0.5 * (eps_mat + eps_mat.T)


# ---------------------------------------------------------------------------
# 2. Batch 2x2 Matrix Null-Cone Solvers & Observer-Local Bloch Readout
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
    """Solve forward null-cone crossing det(Delta_eff) = 0, Delta_eff >= 0."""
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
    """Solve backward null-cone crossing tau_e^- arriving at (idx_r, tau_r)."""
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


def bloch_direction_batch(d_out: np.ndarray) -> np.ndarray:
    """Read unit arrival vectors n_hat in S^2 on observer's 2-channel Bloch sky."""
    tr = np.real(d_out[:, 0, 0] + d_out[:, 1, 1])
    safe_tr = np.where(tr > 1e-12, tr, 1.0)
    nx = np.real(np.einsum("kab,ba->k", d_out, SIGMA_1)) / safe_tr
    ny = np.real(np.einsum("kab,ba->k", d_out, SIGMA_2)) / safe_tr
    nz = np.real(np.einsum("kab,ba->k", d_out, SIGMA_3)) / safe_tr
    vecs = np.column_stack([nx, ny, nz])
    norms = np.linalg.norm(vecs, axis=1, keepdims=True)
    return np.where(norms > 1e-12, vecs / np.maximum(norms, 1e-12), 0.0)


# ---------------------------------------------------------------------------
# 3. Window Metric Estimator with Deterministic Large-m Subsampling
# ---------------------------------------------------------------------------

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
    tau_min: float = 0.075,
    n_ticks: int = 3,
    max_pairs: int | None = 45_000,
    max_gram_events: int | None = 360,
) -> dict[str, Any]:
    """
    Operational Robb-Bondi-Synge echo survey and weighted least-squares fit of
    g_eff(p; ell), breakdown index Xi(p; ell), and Lorentzian Gram spectrum.
    """
    n_nodes = len(h_tilde)
    all_idx = np.arange(n_nodes)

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
            "m_clocks": int(m_clocks),
            "total_pairs": 0,
            "used_pairs": 0,
            "subsampled": False,
            "gram_events_used": 0,
            "underdetermined": True,
            "xi": 1.0,
            "gram_1_3_frac": 0.0,
            "g_eff": np.full((4, 4), np.nan),
        }

    dt_step = 0.32 * ell_window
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

        # EXACT observer-locality patch: negative incoming Bloch direction at A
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

    def compute_ds2_for_pairs(
        ia_arr: np.ndarray, ib_arr: np.ndarray, local_rng: np.random.Generator
    ) -> tuple[np.ndarray, np.ndarray]:
        ci, cj = ev_clocks[ia_arr], ev_clocks[ib_arr]
        tau_a, tau_b = ev_taus[ia_arr], ev_taus[ib_arr]
        eps_ab = eps_link_mat[ci, cj]
        same_clock = ci == cj
        diff_mask = ~same_clock

        ds2_clean = np.zeros(len(ia_arr), dtype=np.float64)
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

        ov_ab = p_ov[ci, cj]
        r_scale = np.sqrt(np.abs(ds2_clean) + tau_min ** 2)
        tilt_spread = 0.38 * r_scale * np.sqrt(np.maximum(0.0, 1.0 - ov_ab))
        therm_spread = np.where(absorber_mask[ci] | absorber_mask[cj], 4.5, 0.0)
        sigma_tau_ab = np.sqrt(tau_min ** 2 + tilt_spread ** 2 + therm_spread ** 2)

        n_pulses = 5
        pulse_jit = local_rng.normal(0.0, 1.0, size=(len(ia_arr), n_pulses)) * (
            2.0 * r_scale[:, None] * sigma_tau_ab[:, None]
        )
        clutter_shift = (
            0.12
            * (1.0 - ov_ab)[:, None]
            * (r_scale[:, None] ** 2)
            * local_rng.exponential(1.0, size=(len(ia_arr), n_pulses))
        )
        ds2_packets = ds2_clean[:, None] + pulse_jit + clutter_shift
        ds2_mean = np.mean(ds2_packets, axis=1)
        ds2_var = (
            np.var(ds2_packets, axis=1, ddof=1)
            + (2.0 * r_scale * tau_min) ** 2
            + tau_min ** 4
        )
        return ds2_mean, ds2_var

    total_pairs = n_events * (n_events - 1) // 2
    if max_pairs is not None and total_pairs > max_pairs:
        subsampled = True
        if n_events <= 2500:
            ia_full, ib_full = np.triu_indices(n_events, k=1)
            sel = rng.choice(total_pairs, size=max_pairs, replace=False)
            ia, ib = ia_full[sel], ib_full[sel]
        else:
            pairs_set: set[tuple[int, int]] = set()
            while len(pairs_set) < max_pairs:
                batch_a = rng.integers(0, n_events, size=max_pairs - len(pairs_set) + 1024)
                batch_b = rng.integers(0, n_events, size=max_pairs - len(pairs_set) + 1024)
                for x, y in zip(batch_a.tolist(), batch_b.tolist()):
                    if x != y:
                        pairs_set.add((x, y) if x < y else (y, x))
                        if len(pairs_set) == max_pairs:
                            break
            arr = np.array(sorted(pairs_set), dtype=np.int64)
            ia, ib = arr[:, 0], arr[:, 1]
    else:
        subsampled = False
        ia, ib = np.triu_indices(n_events, k=1)

    ds2_mean, ds2_var = compute_ds2_for_pairs(ia, ib, rng)
    w_ab = 1.0 / ds2_var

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
            "m_clocks": int(m_clocks),
            "total_pairs": int(total_pairs),
            "used_pairs": int(len(ia)),
            "subsampled": bool(subsampled),
            "gram_events_used": 0,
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
    num_err = float(np.sum(w_ab * ((ds2_pred - ds2_mean) ** 2 + ds2_var)))
    den_norm = float(np.sum(w_ab * (ds2_mean ** 2 + ds2_var)))
    xi = float(np.sqrt(num_err / max(den_norm, 1e-15)))

    if not subsampled and (max_gram_events is None or n_events <= max_gram_events):
        n_g = n_events
        ds2_mat = np.zeros((n_g, n_g), dtype=np.float64)
        ds2_mat[ia, ib] = ds2_mean
        ds2_mat[ib, ia] = ds2_mean
        g_nvar = ev_nvar
        g_clocks = ev_clocks
    else:
        n_g = min(n_events, max_gram_events if max_gram_events is not None else n_events)
        ev_sub = np.sort(rng.choice(n_events, size=n_g, replace=False))
        ga, gb = np.triu_indices(n_g, k=1)
        g_ds2_mean, _ = compute_ds2_for_pairs(ev_sub[ga], ev_sub[gb], rng)
        ds2_mat = np.zeros((n_g, n_g), dtype=np.float64)
        ds2_mat[ga, gb] = g_ds2_mean
        ds2_mat[gb, ga] = g_ds2_mean
        g_nvar = ev_nvar[ev_sub]
        g_clocks = ev_clocks[ev_sub]

    clean_candidates = np.where(~absorber_mask[g_clocks])[0]
    idx_0 = int(clean_candidates[0]) if len(clean_candidates) > 0 else 0
    ds0 = ds2_mat[idx_0]
    gram_raw = 0.5 * (ds0[:, None] + ds0[None, :] - ds2_mat)

    node_rel = 1.0 / np.sqrt(g_nvar)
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
        "m_clocks": int(m_clocks),
        "total_pairs": int(total_pairs),
        "used_pairs": int(len(ia)),
        "subsampled": bool(subsampled),
        "gram_events_used": int(n_g),
        "underdetermined": False,
        "xi": xi,
        "gram_1_3_frac": gram_1_3_frac,
        "g_eff": g_eff,
    }


def analyze_xi_curve(
    ell_grid: list[float], rows: list[dict[str, Any]], rise_tol: float = 0.005
) -> dict[str, Any]:
    """Check whether Xi(ell) forms a genuine U-shape (interior minimum)."""
    valid = [(ell, r["xi"]) for ell, r in zip(ell_grid, rows) if not r["underdetermined"]]
    if len(valid) < 3:
        return {
            "n_valid": len(valid),
            "is_u_shape": False,
            "is_strict_interior_min": False,
            "ell_min": None,
            "xi_min": None,
            "left_drop": 0.0,
            "right_rise": 0.0,
            "xi_first_valid": valid[0][1] if valid else None,
            "xi_last_valid": valid[-1][1] if valid else None,
        }
    ells = [v[0] for v in valid]
    xis = [v[1] for v in valid]
    idx_min = int(np.argmin(xis))
    left_drop = float(xis[0] - xis[idx_min])
    right_rise = float(xis[-1] - xis[idx_min])
    strict_interior = 0 < idx_min < len(valid) - 1
    is_u = bool(strict_interior and left_drop > rise_tol and right_rise > rise_tol)
    return {
        "n_valid": len(valid),
        "is_u_shape": is_u,
        "is_strict_interior_min": bool(strict_interior),
        "ell_min": float(ells[idx_min]),
        "xi_min": float(xis[idx_min]),
        "left_drop": left_drop,
        "right_rise": right_rise,
        "xi_first_valid": float(xis[0]),
        "xi_last_valid": float(xis[-1]),
    }


def extract_metric_summary(g_eff: np.ndarray) -> dict[str, float | None]:
    if not np.all(np.isfinite(g_eff)):
        return {
            "g_00": None,
            "neg_third_tr_g_ab": None,
            "max_abs_g_0a": None,
            "delta_g00": None,
            "delta_spatial": None,
            "temp_spatial_ratio": None,
        }
    g00 = float(g_eff[0, 0])
    sp = -float(np.trace(g_eff[1:, 1:])) / 3.0
    max_g0a = float(np.max(np.abs(g_eff[0, 1:])))
    dg00 = 1.0 - g00
    dsp = sp - 1.0
    ratio = float(dsp / dg00) if abs(dg00) > 1e-4 else None
    return {
        "g_00": g00,
        "neg_third_tr_g_ab": sp,
        "max_abs_g_0a": max_g0a,
        "delta_g00": dg00,
        "delta_spatial": dsp,
        "temp_spatial_ratio": ratio,
    }


def run_single_config(
    n_nodes: int,
    seed: int,
    ell_grid: list[float],
    m_wires: int = 6,
    n_mass: int = 14,
    max_eps: float = 0.21,
    theta_def: float = 0.52,
    pin_strength: float = 1.75,
    max_pairs: int = 45_000,
    max_gram_events: int = 360,
    run_gate2: bool = False,
    label: str = "baseline",
) -> dict[str, Any]:
    t_start = time.perf_counter()
    rng = np.random.default_rng(seed)

    h_tilde = sample_gue2_states(rng, n_nodes, scale=2.15)
    t0_wild = rng.uniform(-50000.0, 50000.0, size=n_nodes)
    u_haar = sample_haar_frames(rng, n_nodes, m_wires=m_wires, k_chan=2)

    _, _, mu_flat_ref = compute_polar_transport_and_mismatch(
        h_tilde,
        np.broadcast_to(
            np.eye(m_wires, 2, dtype=np.complex128), (n_nodes, m_wires, 2)
        ).copy(),
    )
    med_scores = np.median(mu_flat_ref, axis=1)
    idx_obs = int(np.argmin(med_scores))

    dist_from_obs = mu_flat_ref[idx_obs]
    mass_anchor_candidates = np.where((dist_from_obs >= 2.3) & (dist_from_obs <= 2.9))[0]
    if len(mass_anchor_candidates) == 0:
        idx_mass_anchor = int(np.argmin(np.abs(dist_from_obs - 2.6)))
    else:
        idx_mass_anchor = int(mass_anchor_candidates[0])
    idx_mass_nodes = np.argsort(mu_flat_ref[idx_mass_anchor])[:n_mass]

    n_abs = max(10, int(round(0.045 * n_nodes)))
    absorber_mask = np.zeros(n_nodes, dtype=bool)
    eligible = np.setdiff1d(np.arange(n_nodes), np.append(idx_mass_nodes, idx_obs))
    absorber_mask[rng.choice(eligible, size=min(n_abs, len(eligible)), replace=False)] = True

    u_cond = relax_grassmannian_patch(
        rng,
        h_tilde,
        u_haar,
        idx_mass_nodes,
        n_steps=24,
        ell_0=1.65,
        micro_jitter=0.045,
        theta_def=theta_def,
        pin_strength=pin_strength,
    )
    q_cond, p_cond, mu_cond = compute_polar_transport_and_mismatch(h_tilde, u_cond)
    pot_cond = build_schur_potential(mu_cond, p_cond, idx_mass_nodes, max_eps=max_eps)
    eps_link_cond = chord_link_dressing_matrix(mu_cond, pot_cond, chunk_size=32)

    q_soup, p_soup, _ = compute_polar_transport_and_mismatch(h_tilde, u_haar)
    pot_soup = np.zeros(n_nodes, dtype=np.float64)
    eps_link_soup = np.zeros((n_nodes, n_nodes), dtype=np.float64)

    res_soup = evaluate_window_metric(
        np.random.default_rng(101), h_tilde, q_soup, p_soup, t0_wild,
        pot_soup, eps_link_soup, absorber_mask, idx_obs, idx_obs,
        ell_window=1.80, max_pairs=max_pairs, max_gram_events=max_gram_events,
    )
    res_meso = evaluate_window_metric(
        np.random.default_rng(101), h_tilde, q_cond, p_cond, t0_wild,
        pot_cond, eps_link_cond, absorber_mask, idx_obs, idx_obs,
        ell_window=1.80, max_pairs=max_pairs, max_gram_events=max_gram_events,
    )

    gate2 = None
    if run_gate2:
        t0_zero = np.zeros(n_nodes, dtype=np.float64)
        res_zero = evaluate_window_metric(
            np.random.default_rng(101), h_tilde, q_cond, p_cond, t0_zero,
            pot_cond, eps_link_cond, absorber_mask, idx_obs, idx_obs,
            ell_window=1.80, max_pairs=max_pairs, max_gram_events=max_gram_events,
        )
        res_no_abs = evaluate_window_metric(
            np.random.default_rng(101), h_tilde, q_cond, p_cond, t0_wild,
            pot_cond, eps_link_cond, np.zeros(n_nodes, dtype=bool), idx_obs, idx_obs,
            ell_window=1.80, max_pairs=max_pairs, max_gram_events=max_gram_events,
        )
        gate2 = {
            "dial_drift": float(np.max(np.abs(res_meso["g_eff"] - res_zero["g_eff"]))),
            "absorber_shift": float(np.max(np.abs(res_meso["g_eff"] - res_no_abs["g_eff"]))),
            "n_absorbers": int(np.sum(absorber_mask)),
        }

    ext_curve = []
    mass_curve = []
    for k_idx, ell_val in enumerate(ell_grid):
        r_e = evaluate_window_metric(
            np.random.default_rng(300 + k_idx), h_tilde, q_cond, p_cond, t0_wild,
            pot_cond, eps_link_cond, absorber_mask, idx_obs, idx_obs,
            ell_window=ell_val, max_pairs=max_pairs, max_gram_events=max_gram_events,
        )
        r_m = evaluate_window_metric(
            np.random.default_rng(500 + k_idx), h_tilde, q_cond, p_cond, t0_wild,
            pot_cond, eps_link_cond, absorber_mask, idx_obs, idx_mass_anchor,
            ell_window=ell_val, max_pairs=max_pairs, max_gram_events=max_gram_events,
        )
        ext_curve.append({
            "ell": float(ell_val),
            "m_clocks": r_e["m_clocks"],
            "total_pairs": r_e["total_pairs"],
            "used_pairs": r_e["used_pairs"],
            "subsampled": r_e["subsampled"],
            "gram_events_used": r_e["gram_events_used"],
            "underdetermined": r_e["underdetermined"],
            "xi": float(r_e["xi"]),
            "gram_1_3_frac": float(r_e["gram_1_3_frac"]),
        })
        mass_curve.append({
            "ell": float(ell_val),
            "m_clocks": r_m["m_clocks"],
            "total_pairs": r_m["total_pairs"],
            "used_pairs": r_m["used_pairs"],
            "subsampled": r_m["subsampled"],
            "gram_events_used": r_m["gram_events_used"],
            "underdetermined": r_m["underdetermined"],
            "xi": float(r_m["xi"]),
            "gram_1_3_frac": float(r_m["gram_1_3_frac"]),
        })

    g4_ext = evaluate_window_metric(
        np.random.default_rng(777), h_tilde, q_cond, p_cond, t0_wild,
        pot_cond, eps_link_cond, absorber_mask, idx_obs, idx_obs,
        ell_window=1.65, max_pairs=max_pairs, max_gram_events=max_gram_events,
    )
    g4_mass = evaluate_window_metric(
        np.random.default_rng(777), h_tilde, q_cond, p_cond, t0_wild,
        pot_cond, eps_link_cond, absorber_mask, idx_obs, idx_mass_anchor,
        ell_window=1.65, max_pairs=max_pairs, max_gram_events=max_gram_events,
    )

    elapsed = time.perf_counter() - t_start
    return {
        "label": label,
        "n_nodes": int(n_nodes),
        "seed": int(seed),
        "n_mass": int(n_mass),
        "max_eps": float(max_eps),
        "theta_def": float(theta_def),
        "pin_strength": float(pin_strength),
        "max_pairs_cap": int(max_pairs),
        "max_gram_events_cap": int(max_gram_events),
        "elapsed_s": round(elapsed, 2),
        "gate1": {
            "soup_xi": float(res_soup["xi"]),
            "soup_gram_1_3_pct": 100.0 * float(res_soup["gram_1_3_frac"]),
            "cond_xi": float(res_meso["xi"]),
            "cond_gram_1_3_pct": 100.0 * float(res_meso["gram_1_3_frac"]),
        },
        "gate2": gate2,
        "gate3_exterior": ext_curve,
        "gate3_exterior_diag": analyze_xi_curve(ell_grid, ext_curve),
        "gate3_mass": mass_curve,
        "gate3_mass_diag": analyze_xi_curve(ell_grid, mass_curve),
        "gate4_exterior": extract_metric_summary(g4_ext["g_eff"]),
        "gate4_mass": extract_metric_summary(g4_mass["g_eff"]),
    }


def main() -> None:
    ell_grid = [0.55, 0.85, 1.25, 1.75, 2.35, 3.20, 4.40, 5.80]
    scaling_ns = [220, 350, 500, 700]
    seeds = [20270101, 20270102, 20270103]
    max_pairs = 45_000
    max_gram_events = 360

    print("=" * 82)
    print("PROJECT BARBAROSA — MULTI-SCALE EMERGENT METRIC SCALING SWEEP (C^12)")
    print(f"Ladder N={scaling_ns} | seeds={seeds} | max_pairs={max_pairs} | max_gram={max_gram_events}")
    print("=" * 82)

    all_runs: list[dict[str, Any]] = []

    for n_nodes in scaling_ns:
        run_seeds = seeds if n_nodes <= 500 else seeds[:2]
        for s_idx, seed in enumerate(run_seeds):
            res = run_single_config(
                n_nodes=n_nodes,
                seed=seed,
                ell_grid=ell_grid,
                max_pairs=max_pairs,
                max_gram_events=max_gram_events,
                run_gate2=(s_idx == 0 and n_nodes in (220, 350)),
                label="baseline",
            )
            all_runs.append(res)
            ed = res["gate3_exterior_diag"]
            md = res["gate3_mass_diag"]
            g4m = res["gate4_mass"]
            print(
                f"[base N={n_nodes:3d} seed={seed}] {res['elapsed_s']:5.1f}s | "
                f"G1 Gram {res['gate1']['cond_gram_1_3_pct']:5.2f}% (soup {res['gate1']['soup_gram_1_3_pct']:5.2f}%) | "
                f"Ext Xi min={ed['xi_min']:.4f}@{ed['ell_min']} rise={ed['right_rise']:+.4f} U={ed['is_u_shape']} | "
                f"Mass Xi min={md['xi_min']:.4f}@{md['ell_min']} rise={md['right_rise']:+.4f} U={md['is_u_shape']} | "
                f"G4 Mass g00={g4m['g_00']:+.4f} sp={g4m['neg_third_tr_g_ab']:+.4f}"
            )
            if res["gate2"] is not None:
                print(
                    f"   -> [G2 N={n_nodes}] dial_drift={res['gate2']['dial_drift']:.2e} | "
                    f"absorber_shift={res['gate2']['absorber_shift']:.4f} ({res['gate2']['n_absorbers']} absorbers)"
                )

    strong_configs = [
        {"label": "strong_mod", "n_nodes": 350, "n_mass": 18, "max_eps": 0.45, "theta_def": 0.72, "pin_strength": 2.5},
        {"label": "strong_high", "n_nodes": 350, "n_mass": 24, "max_eps": 0.65, "theta_def": 0.90, "pin_strength": 3.5},
        {"label": "strong_high", "n_nodes": 500, "n_mass": 28, "max_eps": 0.65, "theta_def": 0.90, "pin_strength": 3.5},
    ]
    print("\n" + "-" * 82)
    print("STRONGER-MASS DEFECT COMPARISON (Testing whether weak dressing masks macro rise)")
    print("-" * 82)
    for cfg in strong_configs:
        for seed in seeds[:2]:
            res = run_single_config(
                n_nodes=cfg["n_nodes"],
                seed=seed,
                ell_grid=ell_grid,
                n_mass=cfg["n_mass"],
                max_eps=cfg["max_eps"],
                theta_def=cfg["theta_def"],
                pin_strength=cfg["pin_strength"],
                max_pairs=max_pairs,
                max_gram_events=max_gram_events,
                run_gate2=False,
                label=cfg["label"],
            )
            all_runs.append(res)
            ed = res["gate3_exterior_diag"]
            md = res["gate3_mass_diag"]
            g4m = res["gate4_mass"]
            print(
                f"[{cfg['label']:11s} N={cfg['n_nodes']} eps={cfg['max_eps']:.2f} seed={seed}] {res['elapsed_s']:5.1f}s | "
                f"Ext min={ed['xi_min']:.4f}@{ed['ell_min']} rise={ed['right_rise']:+.4f} U={ed['is_u_shape']} | "
                f"Mass min={md['xi_min']:.4f}@{md['ell_min']} rise={md['right_rise']:+.4f} U={md['is_u_shape']} | "
                f"G4 Mass g00={g4m['g_00']:+.4f} sp={g4m['neg_third_tr_g_ab']:+.4f} "
                f"ratio={g4m['temp_spatial_ratio'] if g4m['temp_spatial_ratio'] is not None else 'n/a'}"
            )

    out_dir = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "results", "2027-01-01"
    )
    os.makedirs(out_dir, exist_ok=True)
    json_path = os.path.join(out_dir, "emergent_metric_scaling_sweep.json")
    payload = {
        "date": "2027-01-01",
        "ell_grid": ell_grid,
        "max_pairs_cap": max_pairs,
        "max_gram_events_cap": max_gram_events,
        "runs": all_runs,
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(f"\nSaved JSON results to: {json_path}")
    print("=" * 82)


if __name__ == "__main__":
    main()
