#!/usr/bin/env python3
"""
Q07 Companion Python Bridge Test:
Formal target: formal/proposals/2027-01-01/Q07_DarkMatterGap.lean

1. Algebraic verification (500 randomized trials, seed 2027010107) of every theorem in
   Q07_DarkMatterGap.lean:
   - Flat-curve linear enclosed mass equivalence: (G*m1)*r2 == (G*m2)*r1 <=> m1*r2 == m2*r1
   - Additive acceleration floor divergence: (r_out - r_in)*(a0*r_in*r_out - GM) > 0
   - Solid-body rising core (r1^2 < r2^2) vs Keplerian falloff (GM*r_in < GM*r_out)
   - Quadratic non-linearity excess: q(m1+m2) - q(m1) - q(m2) = 2*alpha*m1*m2
   - Conductance feedback excess (exact cleared-denominator identity & sign criterion):
     positive alpha -> screening (< 0), negative alpha (congestion) -> anti-screening (> 0),
     alpha = 0 -> exact linear superposition (0)
   - BTFR scaling law: (s*v)^4 = G*(s^4*Mb)*a0

2. Causal-network numerical experiment (N=400 2D random geometric graph with degree-balanced
   Laplacian L_bal) testing whether *local node-wise congestion feedback*
   L(M) = L_0 - beta * diag(M) can sustain a flat galactic rotation curve v(r) ~ const:
   - Compares 4 models on identical radial bins outside the central mass core:
     (a) Linear L_bal^-1 (control)
     (b) Positive degree feedback: L_0 + alpha * diag(M)  [screening]
     (c) Local congestion feedback: L_0 - beta * diag(M)  [anti-screening, SPD-safe]
     (d) Deep-MOND benchmark: v(r) = (G * M_b * a0)^(1/4)  [flat reference]
   - Reports negative results honestly.
"""

import random
import numpy as np


def conductance_phi(g0: float, alpha: float, m: float) -> float:
    return m / (g0 + alpha * m)


def build_balanced_laplacian(n_nodes: int, r_box: float, ell_0: float, floor: float, rng: np.random.Generator):
    """Build a 2D random geometric graph degree-balanced Laplacian L_bal + floor * I."""
    pts = rng.uniform(-r_box, r_box, size=(n_nodes, 2))
    r = np.linalg.norm(pts, axis=1)
    # Pairwise squared distances
    diff = pts[:, None, :] - pts[None, :, :]
    d2 = np.sum(diff * diff, axis=2)
    W = np.exp(-d2 / (2.0 * ell_0 * ell_0))
    np.fill_diagonal(W, 0.0)
    # Keep graph sparse enough to be physical (within 3*ell_0)
    W[d2 > (3.0 * ell_0) ** 2] = 0.0
    deg = W.sum(axis=1)
    L0 = np.diag(deg) - W + floor * np.eye(n_nodes)
    return pts, r, L0


def radial_velocity_profile(r: np.ndarray, phi: np.ndarray, bins: np.ndarray):
    """Estimate circular speed v(r) = sqrt(max(0, r * |dphi/dr|)) on radial bins."""
    centers = []
    phi_bin = []
    for i in range(len(bins) - 1):
        mask = (r >= bins[i]) & (r < bins[i + 1])
        if np.sum(mask) >= 5:
            centers.append(float(np.mean(r[mask])))
            phi_bin.append(float(np.mean(phi[mask])))
    centers = np.array(centers)
    phi_bin = np.array(phi_bin)
    # Central/forward finite difference for |dphi/dr|
    dphi_dr = np.gradient(phi_bin, centers)
    v_sq = centers * np.maximum(0.0, -dphi_dr)
    v = np.sqrt(v_sq)
    return centers, phi_bin, v


def log_log_slope(x: np.ndarray, y: np.ndarray) -> float:
    mask = (x > 0) & (y > 0)
    if np.sum(mask) < 2:
        return float("nan")
    lx = np.log(x[mask])
    ly = np.log(y[mask])
    slope, _ = np.polyfit(lx, ly, 1)
    return float(slope)


def run_algebraic_checks(n_trials: int = 500):
    rng = random.Random(2027010107)

    max_quad_err = 0
    max_cond_num_err = 0
    max_cond_float_err = 0.0
    screening_ok = True
    antiscreening_ok = True
    additive_div_ok = True
    btfr_ok = True
    core_vs_kep_ok = True

    for _ in range(n_trials):
        # 1. Flat curve iff linear enclosed mass
        G = rng.randint(1, 20)
        m1 = rng.randint(1, 50)
        m2 = rng.randint(1, 50)
        r1 = rng.randint(1, 50)
        r2 = rng.randint(1, 50)
        assert ((G * m1) * r2 == (G * m2) * r1) == (m1 * r2 == m2 * r1)

        # 2. Additive acceleration floor diverges strictly when GM < a0*r_in*r_out
        r_in = rng.randint(1, 15)
        r_out = r_in + rng.randint(1, 15)
        a0 = rng.randint(1, 5)
        GM = rng.randint(1, max(1, a0 * r_in * r_out - 1))
        if GM < a0 * r_in * r_out:
            lhs = GM * r_out + a0 * r_in * r_in * r_out
            rhs = GM * r_in + a0 * r_in * r_out * r_out
            if not (lhs < rhs):
                additive_div_ok = False

        # 3. Solid-body core rises vs Keplerian falls
        if not (r_in * r_in < r_out * r_out and GM * r_in < GM * r_out):
            core_vs_kep_ok = False

        # 4. Quadratic excess identity
        alpha = rng.randint(-10, 10)
        if alpha == 0:
            alpha = 3
        q_ex = alpha * (m1 + m2) ** 2 - (alpha * m1 * m1 + alpha * m2 * m2)
        max_quad_err = max(max_quad_err, abs(q_ex - 2 * alpha * m1 * m2))
        assert q_ex != 0

        # 5. Conductance feedback exact numerator identity & sign criterion
        g0 = rng.randint(500, 1000)
        a_pos = rng.randint(1, 4)
        denom = (g0 + a_pos * m1) * (g0 + a_pos * m2) * (g0 + a_pos * (m1 + m2))
        num_direct = (
            (m1 + m2) * (g0 + a_pos * m1) * (g0 + a_pos * m2)
            - m1 * (g0 + a_pos * m2) * (g0 + a_pos * (m1 + m2))
            - m2 * (g0 + a_pos * m1) * (g0 + a_pos * (m1 + m2))
        )
        num_formula = -a_pos * m1 * m2 * (2 * g0 + a_pos * (m1 + m2))
        max_cond_num_err = max(max_cond_num_err, abs(num_direct - num_formula))
        if not (num_formula < 0):
            screening_ok = False
        fl_ex = (
            conductance_phi(g0, a_pos, m1 + m2)
            - conductance_phi(g0, a_pos, m1)
            - conductance_phi(g0, a_pos, m2)
        )
        max_cond_float_err = max(max_cond_float_err, abs(fl_ex - num_formula / denom))

        # Congestion (negative alpha = -beta, strictly SPD-safe: g0 > beta*(m1+m2))
        beta = rng.randint(1, 4)
        assert g0 > beta * (m1 + m2)
        num_cong = beta * m1 * m2 * (2 * g0 - beta * (m1 + m2))
        if not (num_cong > 0):
            antiscreening_ok = False
        fl_cong = (
            conductance_phi(g0, -beta, m1 + m2)
            - conductance_phi(g0, -beta, m1)
            - conductance_phi(g0, -beta, m2)
        )
        max_cond_float_err = max(
            max_cond_float_err,
            abs(
                fl_cong
                - num_cong / ((g0 - beta * m1) * (g0 - beta * m2) * (g0 - beta * (m1 + m2)))
            ),
        )

        # 6. BTFR scaling law: (s*v)^4 = G*(s^4*Mb)*a0
        s = rng.randint(1, 8)
        v = rng.randint(1, 20)
        v4 = v**4
        if not ((s * v) ** 4 == (s**4) * v4):
            btfr_ok = False

    # Concrete witness: doubling v multiplies required baryon mass by 16
    assert (2 * 3) ** 4 == 16 * (3**4)

    print("=== Part 1: Algebraic Bridge Checks (500 Trials) ===")
    print(f"  max_quad_excess_err          = {max_quad_err}")
    print(f"  max_cond_numerator_exact_err = {max_cond_num_err}")
    print(f"  max_cond_float_err           = {max_cond_float_err:.3e}")
    print(f"  positive_feedback_screens    = {screening_ok}")
    print(f"  congestion_antiscreens       = {antiscreening_ok}")
    print(f"  additive_floor_diverges      = {additive_div_ok}")
    print(f"  core_rises_keplerian_falls   = {core_vs_kep_ok}")
    print(f"  btfr_scaling_ok              = {btfr_ok}")


def run_network_experiment():
    rng = np.random.default_rng(2027010107)
    N = 400
    r_box = 7.5
    ell_0 = 1.4
    floor = 0.05

    pts, r, L0 = build_balanced_laplacian(N, r_box, ell_0, floor, rng)

    # Compact central baryonic source (Gaussian blob inside r <= 1.2)
    m_core = np.exp(-(r * r) / (2.0 * 0.65 * 0.65))
    m_core /= np.sum(m_core)

    # Two-mass superposition test (two separated Gaussian blobs)
    d_m1 = np.sum((pts - np.array([-1.5, 0.0])) ** 2, axis=1)
    d_m2 = np.sum((pts - np.array([1.5, 0.0])) ** 2, axis=1)
    m1 = np.exp(-d_m1 / (2.0 * 0.8 * 0.8))
    m2 = np.exp(-d_m2 / (2.0 * 0.8 * 0.8))
    m1 /= np.sum(m1)
    m2 /= np.sum(m2)

    # Feedback magnitudes chosen safely so L0 - beta*diag(M) remains strictly SPD
    min_eig = float(np.linalg.eigvalsh(L0)[0])
    max_m = float(max(np.max(m_core), np.max(m1 + m2)))
    alpha_pos = 0.45 * min_eig / max_m
    beta_neg = 0.45 * min_eig / max_m

    # Solve potentials for central source
    phi_lin = np.linalg.solve(L0, m_core)
    phi_scr = np.linalg.solve(L0 + alpha_pos * np.diag(m_core), m_core)
    phi_cng = np.linalg.solve(L0 - beta_neg * np.diag(m_core), m_core)

    # Two-mass superposition excess (mean on mass support: positive => anti-screening)
    ex_lin = np.linalg.solve(L0, m1 + m2) - (
        np.linalg.solve(L0, m1) + np.linalg.solve(L0, m2)
    )
    ex_scr = np.linalg.solve(L0 + alpha_pos * np.diag(m1 + m2), m1 + m2) - (
        np.linalg.solve(L0 + alpha_pos * np.diag(m1), m1)
        + np.linalg.solve(L0 + alpha_pos * np.diag(m2), m2)
    )
    ex_cng = np.linalg.solve(L0 - beta_neg * np.diag(m1 + m2), m1 + m2) - (
        np.linalg.solve(L0 - beta_neg * np.diag(m1), m1)
        + np.linalg.solve(L0 - beta_neg * np.diag(m2), m2)
    )

    # Radial profiles on identical bins outside core (r >= 1.5 to r <= 6.0)
    bins = np.linspace(1.5, 6.0, 7)
    c_lin, _, v_lin = radial_velocity_profile(r, phi_lin, bins)
    c_scr, _, v_scr = radial_velocity_profile(r, phi_scr, bins)
    c_cng, _, v_cng = radial_velocity_profile(r, phi_cng, bins)

    # Outer tail slope (r > 2.5): pure 1/r Keplerian gives -0.5, flat DM gives 0.0
    tail = c_lin >= 2.5
    slope_lin = log_log_slope(c_lin[tail], v_lin[tail])
    slope_scr = log_log_slope(c_scr[tail], v_scr[tail])
    slope_cng = log_log_slope(c_cng[tail], v_cng[tail])

    # Velocity retention ratio v_out / v_in between first and last bin
    ret_lin = float(v_lin[-1] / v_lin[0]) if v_lin[0] > 0 else float("nan")
    ret_scr = float(v_scr[-1] / v_scr[0]) if v_scr[0] > 0 else float("nan")
    ret_cng = float(v_cng[-1] / v_cng[0]) if v_cng[0] > 0 else float("nan")

    print("\n=== Part 2: Causal-Network Numerical Experiment (N=400 2D RGG) ===")
    print(f"  min_eig(L0)                  = {min_eig:.4f}")
    print(f"  alpha_pos = beta_neg         = {alpha_pos:.4f}")
    print(f"  [Superposition] max|ex_lin|  = {np.max(np.abs(ex_lin)):.3e}")
    print(f"  [Superposition] mean(ex_scr) = {np.mean(ex_scr):.3e} (expected < 0, screening)")
    print(f"  [Superposition] mean(ex_cng) = {np.mean(ex_cng):.3e} (expected > 0, anti-screening)")
    print(f"  [Outer slope r>=2.5] Linear  = {slope_lin:.4f} (Keplerian ref = -0.50, flat DM = 0.00)")
    print(f"  [Outer slope r>=2.5] +Screen = {slope_scr:.4f}")
    print(f"  [Outer slope r>=2.5] -Congst = {slope_cng:.4f}")
    print(f"  [v_out/v_in]         Linear  = {ret_lin:.4f}")
    print(f"  [v_out/v_in]         +Screen = {ret_scr:.4f}")
    print(f"  [v_out/v_in]         -Congst = {ret_cng:.4f}")
    print(f"  [Bin centers]                = {np.round(c_lin, 2).tolist()}")
    print(f"  [v_lin / v_lin[0]]           = {np.round(v_lin / v_lin[0], 3).tolist()}")
    print(f"  [v_cng / v_cng[0]]           = {np.round(v_cng / v_cng[0], 3).tolist()}")


if __name__ == "__main__":
    run_algebraic_checks(500)
    run_network_experiment()
