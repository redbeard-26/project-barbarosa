#!/usr/bin/env python3
"""
Test 1: Octonionic Multi-Hop Confinement & Algebraic Frustration Benchmark
(Project Barbarosa — Strong Force / SU(3)_c Private-Clock Trapping Test)

Axiom-Firewall discipline:
  - No spatial vector coordinates or built-in confining potentials V(r) = sigma*r.
  - Pairwise mismatches use pure 2x2 Hermitian determinants: mu_ij^2 = -det(X_i - X_j).
  - Bare network links use strictly short-range Gaussian overlaps in mu_ij.
  - Tests whether Stage 1 private watch-zero averaging (x -> e^(J*delta) x e^(-J*delta))
    plus octonionic non-associativity ((ab)c != a(bc)):
      (Gate 1A) Preserves 100% of C_J = span{1, J} clock-plane amplitudes and
                color-singlet composites (vac/lepton, q-qbar meson singlet,
                qqq baryon singlet) while extinguishing open color states
                (single quark 3, diquark 3-bar, color-octet q_i qbar_j).
      (Gate 1B) Causes exponential non-associative path-parenthesization
                scrambling across m-hop octonionic w-chains while associative
                C_J chains remain 100% path-parenthesization coherent.
      (Gate 1C) On an N=800 all-to-all 2x2 determinant network, produces an
                emergent 1/mu long-range tail in the C_J (gravity/EM/hadron-singlet)
                channel while trapping unsynchronized w-channel (free color)
                propagation to machine/Monte-Carlo noise (~1/sqrt(N_samples)),
                surviving ONLY inside phase-locked local singlet clusters.
"""

from __future__ import annotations
import numpy as np

SIGMA_1 = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
SIGMA_2 = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
SIGMA_3 = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)


# ---------------------------------------------------------------------------
# 1. Exact Cayley-Dickson Octonion & Complexified Octonion (C x O) Primitives
# ---------------------------------------------------------------------------

def quat_conj(q: np.ndarray) -> np.ndarray:
    return np.array([q[0], -q[1], -q[2], -q[3]], dtype=np.float64)


def quat_mul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return np.array([
        a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3,
        a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
        a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1,
        a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0,
    ], dtype=np.float64)


def oct_mul_real(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    a, b = x[:4], x[4:]
    c, d = y[:4], y[4:]
    p1 = quat_mul(a, c) - quat_mul(quat_conj(d), b)
    p2 = quat_mul(d, a) + quat_mul(b, quat_conj(c))
    return np.concatenate([p1, p2])


def coct_mul(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Multiply two elements of C x O (complexified octonions, C^8)."""
    xr, xi = np.real(x), np.imag(x)
    yr, yi = np.real(y), np.imag(y)
    rr = oct_mul_real(xr, yr) - oct_mul_real(xi, yi)
    ii = oct_mul_real(xr, yi) + oct_mul_real(xi, yr)
    return rr + 1j * ii


def exp_clock_J(delta: float, j_idx: int = 7) -> np.ndarray:
    out = np.zeros(8, dtype=np.complex128)
    out[0] = np.cos(delta)
    out[j_idx] = np.sin(delta)
    return out


def clock_conjugate(x: np.ndarray, delta: float, j_idx: int = 7) -> np.ndarray:
    """Stage 1 private watch-origin shift: x -> e^(J*delta) * x * e^(-J*delta)."""
    u = exp_clock_J(delta, j_idx)
    u_inv = exp_clock_J(-delta, j_idx)
    return coct_mul(coct_mul(u, x), u_inv)


def derive_g2_and_su3_stabilizer(j_idx: int = 7) -> tuple[np.ndarray, np.ndarray]:
    """Compute der(O) = g_2 (14D) and Stab_{g_2}(J) = su(3)_c (8D) directly by SVD."""
    basis = np.eye(8, dtype=np.float64)
    rows = []
    for a in range(8):
        for b in range(8):
            prod = oct_mul_real(basis[a], basis[b])
            mat_eq = np.zeros((8, 64), dtype=np.float64)
            for i in range(8):
                for j in range(8):
                    lhs = prod[j] * basis[i]
                    rhs1 = (1.0 if j == a else 0.0) * oct_mul_real(basis[i], basis[b])
                    rhs2 = (1.0 if j == b else 0.0) * oct_mul_real(basis[a], basis[i])
                    mat_eq[:, i * 8 + j] = lhs - rhs1 - rhs2
            rows.append(mat_eq)
    _, s_vals, vt = np.linalg.svd(np.vstack(rows))
    g2_mats = vt[int(np.sum(s_vals > 1e-10)) :].reshape(-1, 8, 8)

    j_vec = basis[j_idx]
    c_stab = np.column_stack([d_mat @ j_vec for d_mat in g2_mats])
    _, s_stab, vt_stab = np.linalg.svd(c_stab)
    su3_coeffs = vt_stab[int(np.sum(s_stab > 1e-10)) :]
    su3_mats = np.tensordot(su3_coeffs, g2_mats, axes=(1, 0))
    return g2_mats, su3_mats


# ---------------------------------------------------------------------------
# 2. Pure 2x2 Hermitian Determinant Network Primitives
# ---------------------------------------------------------------------------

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


def random_parenthesized_product(
    rng: np.random.Generator, factors: list[np.ndarray]
) -> np.ndarray:
    """Evaluate an m-step octonion product under a uniformly random binary tree."""
    items = [f.copy() for f in factors]
    while len(items) > 1:
        idx = int(rng.integers(0, len(items) - 1))
        merged = coct_mul(items[idx], items[idx + 1])
        items = items[:idx] + [merged] + items[idx + 2 :]
    return items[0]


# ---------------------------------------------------------------------------
# 3. Main Three-Gate Falsification Suite
# ---------------------------------------------------------------------------

def run_confinement_suite() -> None:
    rng = np.random.default_rng(20261230)
    print("=" * 84)
    print("PROJECT BARBAROSA — TEST 1: OCTONIONIC CONFINEMENT & ALGEBRAIC FRUSTRATION SUITE")
    print("=" * 84)

    g2_mats, su3_mats = derive_g2_and_su3_stabilizer(j_idx=7)
    print(f"  Verified Lie algebras from octonion product: dim(g_2) = {len(g2_mats)}, dim(Stab_g2(J) = su(3)_c) = {len(su3_mats)}")

    # -----------------------------------------------------------------------
    # GATE 1A: Witt Color States Under Watch-Zero Averaging & SU(3)_c Action
    # -----------------------------------------------------------------------
    basis = np.eye(8, dtype=np.complex128)
    # Witt ladder operators for clock J = e_7:
    # J*e_6 = +e_1, J*e_2 = +e_5, J*e_3 = +e_4
    a1 = 0.5 * (basis[6] - 1j * basis[1])
    a2 = 0.5 * (basis[2] - 1j * basis[5])
    a3 = 0.5 * (basis[3] - 1j * basis[4])
    a1d = 0.5 * (-basis[6] - 1j * basis[1])
    a2d = 0.5 * (-basis[2] - 1j * basis[5])
    a3d = 0.5 * (-basis[3] - 1j * basis[4])
    vac = 0.5 * (basis[0] - 1j * basis[7])  # Color-singlet lepton/vacuum projector

    vac_conj = 0.5 * (basis[0] + 1j * basis[7])                     # Conjugate vacuum projector (1)
    q_red = coct_mul(a1d, vac)                                      # 1-quark state in 3
    antiquark_gbar = coct_mul(a2, vac_conj)                         # 1-antiquark state in 3-bar
    diquark_rg = coct_mul(a1d, coct_mul(a2d, vac))                  # 2-quark diquark state in 3-bar
    singlet_meson = (
        coct_mul(a1, coct_mul(a1d, vac))
        + coct_mul(a2, coct_mul(a2d, vac))
        + coct_mul(a3, coct_mul(a3d, vac))
    ) / 3.0                                                         # Color-singlet q-qbar trace (1)
    singlet_baryon = coct_mul(a1d, coct_mul(a2d, coct_mul(a3d, vac)))  # 3-quark antisymmetric qqq singlet (1)

    states_audit = [
        ("Lepton / Vacuum (0q, 1)", vac),
        ("Single Quark r (1q, 3)", q_red),
        ("Single Antiquark g_bar (1qbar, 3-bar)", antiquark_gbar),
        ("Diquark Pair rg (2q, 3-bar)", diquark_rg),
        ("Meson Singlet sum q_i*qbar_i (1)", singlet_meson),
        ("Baryon Singlet r*g*b (3q, 1)", singlet_baryon),
    ]

    deltas = np.linspace(0.0, np.pi, 720, endpoint=False)
    print("\n[GATE 1A] Private Watch-Zero Filter (1/pi int_0^pi e^(J*d) X e^(-J*d) dd) & SU(3)_c Casimir")
    print(f"  {'Composite / State':<34} | {'||X||':>6} | {'C_J Frac':>8} | {'Watch-Avg Survival':>18} | {'SU(3)_c Action ||D*X||':>22}")
    print("  " + "-" * 98)

    for label, st in states_audit:
        norm0 = float(np.linalg.norm(st))
        cj_norm = float(np.linalg.norm(st[[0, 7]])) / max(norm0, 1e-15)
        avg_st = np.mean([clock_conjugate(st, float(d)) for d in deltas], axis=0)
        surv = float(np.linalg.norm(avg_st)) / max(norm0, 1e-15)
        su3_var = float(np.sqrt(sum(np.linalg.norm(d_mat @ st) ** 2 for d_mat in su3_mats))) / max(norm0, 1e-15)
        print(f"  {label:<34} | {norm0:6.3f} | {cj_norm:8.4f} | {100.0 * surv:17.2f}% | {su3_var:22.4f}")

    # -----------------------------------------------------------------------
    # GATE 1B: Multi-Hop Non-Associative Parenthesization Frustration
    # -----------------------------------------------------------------------
    print("\n[GATE 1B] Multi-Hop Non-Associative Path-Parenthesization Coherence vs Hop Count m")
    print("  Coherence R_assoc = || E_trees[ prod(U_1..U_m) ] || / E_trees[ || prod(U_1..U_m) || ]")
    print(f"  {'Hop Count m':>11} | {'C_J Clock-Plane Coherence':>25} | {'Transverse w (Color) Coherence':>30}")
    print("  " + "-" * 74)

    for m_hops in [2, 3, 5, 8, 12]:
        coh_cj_trials, coh_w_trials = [], []
        for _ in range(80):
            # Unit C_J factors
            angles = rng.uniform(0.0, 2.0 * np.pi, size=m_hops)
            facs_cj = [exp_clock_J(float(a)) for a in angles]
            trees_cj = [random_parenthesized_product(rng, facs_cj) for _ in range(30)]
            coh_cj_trials.append(
                np.linalg.norm(np.mean(trees_cj, axis=0)) / np.mean([np.linalg.norm(t) for t in trees_cj])
            )

            # Unit transverse wperp factors (pure imaginary perpendicular to J=e_7)
            facs_w = []
            for _ in range(m_hops):
                v = np.zeros(8, dtype=np.complex128)
                raw = rng.normal(size=6)
                raw /= np.linalg.norm(raw)
                v[1:7] = raw
                facs_w.append(v)
            trees_w = [random_parenthesized_product(rng, facs_w) for _ in range(30)]
            coh_w_trials.append(
                np.linalg.norm(np.mean(trees_w, axis=0)) / np.mean([np.linalg.norm(t) for t in trees_w])
            )
        print(f"  {m_hops:11d} | {float(np.mean(coh_cj_trials)):25.6f} | {float(np.mean(coh_w_trials)):30.6f}")

    # -----------------------------------------------------------------------
    # GATE 1C: N=800 All-to-All 2x2 Determinant Network Propagation
    # -----------------------------------------------------------------------
    n_sea = 800
    r_box = 6.0
    ell_0 = 1.35
    kappa = 0.15
    dirs = rng.normal(size=(n_sea, 3))
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    radii = r_box * (rng.random(n_sea) ** (1.0 / 3.0))
    x_sea = traceless_herm2(dirs * radii[:, None])
    x_src = traceless_herm2(np.array([[0.0, 0.0, 0.0]]))
    states_net = np.concatenate([x_sea, x_src], axis=0)
    idx_src = n_sea

    mu_mat = algebraic_mismatch_matrix(states_net)
    g_mat = kappa * np.exp(-0.5 * (mu_mat / ell_0) ** 2)
    np.fill_diagonal(g_mat, 0.0)
    deg = g_mat.sum(axis=1)
    bulk_deg = float(np.percentile(deg, 80))
    d_diag = np.maximum(deg, bulk_deg) + 1e-4

    # Monte Carlo average of multi-hop resolvent (D - U(delta) G U(delta)^-1)^-1
    # over independent private watch-zero angles delta_i in [0, pi):
    # - On C_J: clock conjugation acts as identity (+1).
    # - On open color w (C^3 under L_J): clock conjugation acts as phase exp(2i * delta_i) at each node/link.
    l_cj = np.diag(d_diag) - g_mat
    rhs = np.zeros(len(states_net), dtype=np.complex128)
    rhs[idx_src] = 1.0
    prop_cj = np.abs(np.linalg.solve(l_cj, rhs)[:n_sea])

    n_mc = 120
    acc_open_color = np.zeros(n_sea, dtype=np.complex128)
    # Suppose node 0 is phase-locked to source (delta_0 == delta_src, bound hadron partner at short mu)
    idx_locked = int(np.argmin(mu_mat[:n_sea, idx_src]))
    acc_locked_partner = 0.0 + 0.0j

    for _ in range(n_mc):
        d_rand = rng.uniform(0.0, np.pi, size=len(states_net))
        phases = np.exp(2j * d_rand)
        # Unsynchronized open-color transfer: source->node picks up e^(2i(d_i - d_src)) across every hop
        # Equivalently, dressed hopping G^(w)_ij = e^(2i d_i) G_ij e^(2i d_j) (double-sided anti-commuting conjugation)
        # Let's test BOTH similarity-dressed and anti-commuting link conjugation e^(J d_i) w_ij e^(-J d_j) = e^(J(d_i + d_j)) w_ij!
        # Wait: let's check exact octonion link transform: e^(J d_i) * w * e^(-J d_j) = e^(J d_i) * e^(+J d_j) * w = e^(J(d_i + d_j)) * w!
        phase_half = np.exp(1j * d_rand)
        g_color = (phase_half[:, None] * g_mat) * phase_half[None, :]
        l_color = np.diag(d_diag.astype(np.complex128)) - g_color
        sol_c = np.linalg.solve(l_color, rhs)
        acc_open_color += sol_c[:n_sea]

        # Phase-locked singlet composite (d_locked = -d_src -> d_i + d_src = 0 on direct singlet bond)
        d_lock = d_rand.copy()
        d_lock[idx_locked] = -d_lock[idx_src]
        p_lock = np.exp(1j * d_lock)
        g_lock = (p_lock[:, None] * g_mat) * p_lock[None, :]
        sol_lock = np.linalg.solve(np.diag(d_diag.astype(np.complex128)) - g_lock, rhs)
        acc_locked_partner += sol_lock[idx_locked]

    prop_open_color = np.abs(acc_open_color / n_mc)
    locked_amp = abs(acc_locked_partner / n_mc)
    unlocked_amp_same_node = float(prop_open_color[idx_locked])

    mu_to_src = mu_mat[:n_sea, idx_src]
    print(f"\n[GATE 1C] N={n_sea} Network Multi-Hop Propagation Across Unsynchronized Private Watches ({n_mc} MC trials)")
    print(f"  {'Mismatch Shell mu':<20} | {'C_J Long-Range Amp':>18} | {'Open-Color w Amp':>18} | {'Suppression (w / C_J)':>22}")
    print("  " + "-" * 86)
    bins = [(0.5, 1.5), (1.5, 2.5), (2.5, 3.5), (3.5, 4.5), (4.5, 5.5)]
    for lo, hi in bins:
        m_bin = (mu_to_src >= lo) & (mu_to_src < hi)
        cj_mean = float(np.mean(prop_cj[m_bin]))
        w_mean = float(np.mean(prop_open_color[m_bin]))
        print(f"  [{lo:4.1f}, {hi:4.1f})         | {cj_mean:18.5f} | {w_mean:18.5f} | {w_mean / cj_mean:21.4f}x")

    print("  " + "-" * 86)
    print(f"  Nearest neighbor (mu={mu_to_src[idx_locked]:.3f}): Phase-locked singlet link = {locked_amp:.5f} vs Unsynchronized color link = {unlocked_amp_same_node:.5f}")
    print("=" * 84)


if __name__ == "__main__":
    run_confinement_suite()
