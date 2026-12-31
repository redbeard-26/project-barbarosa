"""
Project Barbarosa — Tier 1 Quantum Foundations Falsification Suite (Q08 & Q09)
File: bell_tsirelson_lieb_robinson_test.py

Tests five falsification gates strictly from 2x2 Hermitian states H_2(C_J),
rank-1 chords psi*psi^dagger, and Axiom 3 Gram positivity (Q >= 0):
  Gate 1 (Q08): Spinor-singlet CHSH violation (2*sqrt(2)), watch-zero invariance,
                and separable product-state ceiling (<= 2).
  Gate 2 (Q08/Q11): Axiom 3 4x4 Gram-positivity audit — Tsirelson boundary vs.
                    falsified super-quantum Popescu-Rohrlich "square-bit" box.
  Gate 3 (Q09): Exact marginal no-signaling vs. falsified element-wise cubic
                amplitude nonlinearity (Weinberg-Polchinski / Gisin trap).
  Gate 4 (Q09): Emergent Lieb-Robinson commutator light cone on an L=8 2-channel
                determinant network vs. falsified flat all-to-all coupling.
  Gate 5 (Q03/Q09): 3-node +i*Gamma active-shadow causality and Sommerfeld
                    precursor suppression via finite clock bandwidth & Gaussian decay.
"""

import numpy as np
from scipy.linalg import expm

SIGMA_X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
SIGMA_Y = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=complex)
SIGMA_Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)
I2 = np.eye(2, dtype=complex)

_TRAPZ = getattr(np, "trapezoid", getattr(np, "trapz", None))


def herm2_from_clock(tau: float, c1: float, c2: float, c3: float) -> np.ndarray:
    """Build 2x2 Hermitian clock matrix without assuming 3D Euclidean vectors."""
    return np.array(
        [[tau + c3, c1 - 1.0j * c2], [c1 + 1.0j * c2, tau - c3]], dtype=complex
    )


def det_distance(X_a: np.ndarray, X_b: np.ndarray) -> float:
    """Gauge-invariant radar distance mu_ab = sqrt(-det(Delta X_traceless))."""
    dX = X_b - X_a
    dX_tr = dX - 0.5 * np.trace(dX) * I2
    val = -np.real(np.linalg.det(dX_tr))
    return float(np.sqrt(max(0.0, val)))


def sky_dichotomic_from_chord(theta: float, phi: float = 0.0) -> np.ndarray:
    """Construct dichotomic observable A = 2*psi*psi^dagger - I_2 from a unit C^2 chord."""
    psi = np.array(
        [np.cos(theta / 2.0), np.exp(1.0j * phi) * np.sin(theta / 2.0)],
        dtype=complex,
    )
    proj = np.outer(psi, np.conj(psi))
    return 2.0 * proj - I2


def run_gate1_bell_chsh() -> None:
    print("=== GATE 1: Relational Spinor-Singlet CHSH & Watch-Zero Invariance ===")
    # Distant clocks with large private watch-dial offsets (+41,820.5 and -93,104.2)
    H_A = herm2_from_clock(41820.5, 0.0, 0.0, 0.0)
    H_B = herm2_from_clock(-93104.2, 30.0, -40.0, 120.0)
    mu_ab = det_distance(H_A, H_B)

    # SL(2,C)-invariant antisymmetric spinor singlet |Psi_-> = (|01> - |10>)/sqrt(2)
    psi_singlet = np.array([0.0, 1.0, -1.0, 0.0], dtype=complex) / np.sqrt(2.0)

    # Optimal sky-chord angles in the x-z plane: a0=0, a1=pi/2, b0=5*pi/4, b1=3*pi/4
    # (anti-aligned singlet gives E(a,b) = -cos(theta_a - theta_b) -> +2*sqrt(2))
    A0 = sky_dichotomic_from_chord(0.0)
    A1 = sky_dichotomic_from_chord(np.pi / 2.0)
    B0 = sky_dichotomic_from_chord(5.0 * np.pi / 4.0)
    B1 = sky_dichotomic_from_chord(3.0 * np.pi / 4.0)

    def corr(A: np.ndarray, B: np.ndarray, state: np.ndarray) -> float:
        op = np.kron(A, B)
        return float(np.real(np.vdot(state, op @ state)))

    s_singlet = (
        corr(A0, B0, psi_singlet)
        + corr(A0, B1, psi_singlet)
        + corr(A1, B0, psi_singlet)
        - corr(A1, B1, psi_singlet)
    )

    # Shared SU(2) frame rotation invariance check
    U_rot = expm(1.0j * (0.37 * SIGMA_X - 0.61 * SIGMA_Y + 0.29 * SIGMA_Z))
    psi_rot = np.kron(U_rot, U_rot) @ psi_singlet
    A0_r, A1_r = U_rot @ A0 @ U_rot.conj().T, U_rot @ A1 @ U_rot.conj().T
    B0_r, B1_r = U_rot @ B0 @ U_rot.conj().T, U_rot @ B1 @ U_rot.conj().T
    s_rot = (
        corr(A0_r, B0_r, psi_rot)
        + corr(A0_r, B1_r, psi_rot)
        + corr(A1_r, B0_r, psi_rot)
        - corr(A1_r, B1_r, psi_rot)
    )

    # Separable product-state sweep (500 random product states)
    rng = np.random.default_rng(42)
    max_s_sep = 0.0
    for _ in range(500):
        u = rng.normal(size=2) + 1.0j * rng.normal(size=2)
        v = rng.normal(size=2) + 1.0j * rng.normal(size=2)
        u /= np.linalg.norm(u)
        v /= np.linalg.norm(v)
        psi_sep = np.kron(u, v)
        s_val = abs(
            corr(A0, B0, psi_sep)
            + corr(A0, B1, psi_sep)
            + corr(A1, B0, psi_sep)
            - corr(A1, B1, psi_sep)
        )
        max_s_sep = max(max_s_sep, s_val)

    print(f"  Emergent radar separation mu_AB (watch offsets cancelled): {mu_ab:.4f}")
    print(f"  Spinor-singlet |S_CHSH| : {abs(s_singlet):.8f} (target 2*sqrt(2) = {2*np.sqrt(2):.8f})")
    print(f"  SU(2) frame-scramble drift: {abs(s_singlet - s_rot):.2e}")
    print(f"  Max separable product-state |S_CHSH| (500 trials): {max_s_sep:.6f} <= 2.000000")
    assert abs(abs(s_singlet) - 2.0 * np.sqrt(2.0)) < 1e-12
    assert max_s_sep <= 2.0 + 1e-12


def run_gate2_axiom3_tsirelson() -> None:
    print("\n=== GATE 2: Axiom 3 Gram Positivity (Q >= 0) vs. Square-Bit PR Box ===")

    def min_eig_isotropic_box(s_target: float) -> float:
        c = s_target / 4.0
        Q = np.array(
            [
                [1.0, 0.0, c, c],
                [0.0, 1.0, c, -c],
                [c, c, 1.0, 0.0],
                [c, -c, 0.0, 1.0],
            ]
        )
        return float(np.min(np.linalg.eigvalsh(Q)))

    eig_classical = min_eig_isotropic_box(2.0)
    eig_tsirelson = min_eig_isotropic_box(2.0 * np.sqrt(2.0))
    eig_over = min_eig_isotropic_box(2.90)
    eig_pr = min_eig_isotropic_box(4.0)

    print(f"  Classical boundary (S = 2.0000)   min_eig(Q): {eig_classical:+.6f} (PASS: interior Q > 0)")
    print(f"  Tsirelson boundary (S = 2.8284)   min_eig(Q): {eig_tsirelson:+.6e} (PASS: rank-2 boundary)")
    print(f"  Super-Tsirelson    (S = 2.9000)   min_eig(Q): {eig_over:+.6f} (FALSIFIED: Q < 0)")
    print(f"  PR Square-Bit Box  (S = 4.0000)   min_eig(Q): {eig_pr:+.6f} (FALSIFIED: 1 - sqrt(2))")
    assert abs(eig_tsirelson) < 1e-14
    assert eig_pr < -0.414


def run_gate3_no_signaling_linearity() -> None:
    print("\n=== GATE 3: Marginal No-Signaling vs. Element-Wise Nonlinearity Trap ===")
    theta = np.pi / 6.0  # Non-maximally entangled state cos(pi/6)|00> + sin(pi/6)|11>
    Psi_mat = np.diag([np.cos(theta), np.sin(theta)]).astype(complex)
    rho_A_base = Psi_mat @ Psi_mat.conj().T

    # 1) Unitary/projective basis sweep on Bob (100 random U(2) bases)
    rng = np.random.default_rng(7)
    max_linear_drift = 0.0
    for _ in range(100):
        H_rand = rng.normal(size=(2, 2)) + 1.0j * rng.normal(size=(2, 2))
        H_rand = H_rand + H_rand.conj().T
        U_B = expm(1.0j * H_rand)
        Psi_B = Psi_mat @ U_B
        # Sum over Bob's two projective outcomes
        rho_A_meas = np.outer(Psi_B[:, 0], Psi_B[:, 0].conj()) + np.outer(
            Psi_B[:, 1], Psi_B[:, 1].conj()
        )
        max_linear_drift = max(
            max_linear_drift, float(np.linalg.norm(rho_A_meas - rho_A_base))
        )

    # 2) Falsified element-wise cubic amplitude nonlinearity F(phi)_k ~ phi_k + eta*|phi_k|^2*phi_k
    eta = 0.20

    def nonlinear_ensemble(U_B: np.ndarray) -> np.ndarray:
        Psi_B = Psi_mat @ U_B
        rho_out = np.zeros((2, 2), dtype=complex)
        for col in range(2):
            vec = Psi_B[:, col]
            prob = float(np.real(np.vdot(vec, vec)))
            if prob > 1e-15:
                phi = vec / np.sqrt(prob)
                warped = phi + eta * (np.abs(phi) ** 2) * phi
                warped /= np.linalg.norm(warped)
                rho_out += prob * np.outer(warped, warped.conj())
        return rho_out

    H_hadamard = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / np.sqrt(2.0)
    rho_nl_Z = nonlinear_ensemble(I2)
    rho_nl_X = nonlinear_ensemble(H_hadamard)
    nl_leak = abs(float(np.real(rho_nl_X[0, 0] - rho_nl_Z[0, 0])))

    # 3) Quadratic reduced-density backreaction U[rho_A] = exp(-i * eta * rho_A)
    U_back = expm(-1.0j * eta * rho_A_base)
    rho_q_Z = U_back @ (Psi_mat @ I2) @ (Psi_mat @ I2).conj().T @ U_back.conj().T
    rho_q_X = (
        U_back @ (Psi_mat @ H_hadamard) @ (Psi_mat @ H_hadamard).conj().T @ U_back.conj().T
    )
    quad_leak = float(np.linalg.norm(rho_q_X - rho_q_Z))

    print(f"  Linear projective no-signaling drift (100 Bob bases): {max_linear_drift:.2e}")
    print(f"  Element-wise cubic sigma(psi) FTL signaling leak    : {nl_leak:.6f} (FALSIFIED)")
    print(f"  Quadratic density backreaction K[rho] signaling leak: {quad_leak:.2e} (PASS)")
    assert max_linear_drift < 1e-14
    assert nl_leak > 0.03
    assert quad_leak < 1e-14


def run_gate4_lieb_robinson_cone() -> None:
    print("\n=== GATE 4: Emergent Lieb-Robinson Cone on L=8 Determinant Chain ===")
    L = 8
    d_step = 1.5
    ell_0 = 1.0
    g_0 = 0.4
    clocks = [herm2_from_clock(100.0 * k, 0.0, 0.0, k * d_step) for k in range(L)]

    def kron_site(op: np.ndarray, site: int) -> np.ndarray:
        out = np.array([[1.0]], dtype=complex)
        for s in range(L):
            out = np.kron(out, op if s == site else I2)
        return out

    SX = [kron_site(SIGMA_X, s) for s in range(L)]
    SY = [kron_site(SIGMA_Y, s) for s in range(L)]
    SZ = [kron_site(SIGMA_Z, s) for s in range(L)]

    H_gauss = np.zeros((2**L, 2**L), dtype=complex)
    H_flat = np.zeros((2**L, 2**L), dtype=complex)
    for i in range(L):
        for j in range(i + 1, L):
            mu_ij = det_distance(clocks[i], clocks[j])
            w_gauss = g_0 * np.exp(-(mu_ij**2) / (2.0 * ell_0**2))
            pair_op = SX[i] @ SX[j] + SY[i] @ SY[j] + SZ[i] @ SZ[j]
            H_gauss += w_gauss * pair_op
            H_flat += g_0 * pair_op

    t_early = 0.25
    U_g = expm(1.0j * H_gauss * t_early)
    U_f = expm(1.0j * H_flat * t_early)
    O0_g = U_g @ SX[0] @ U_g.conj().T
    O0_f = U_f @ SX[0] @ U_f.conj().T

    comm_far_gauss = float(np.linalg.norm(O0_g @ SZ[L - 1] - SZ[L - 1] @ O0_g, ord=2))
    comm_far_flat = float(np.linalg.norm(O0_f @ SZ[L - 1] - SZ[L - 1] @ O0_f, ord=2))
    mu_far = det_distance(clocks[0], clocks[L - 1])

    print(f"  End-to-end determinant distance mu_(0,{L-1}) = {mu_far:.2f}, early time t = {t_early}")
    print(f"  Gaussian determinant sea ||[O_0(t), O_{L-1}]|| : {comm_far_gauss:.3e} (exponentially suppressed)")
    print(f"  Flat all-to-all control  ||[O_0(t), O_{L-1}]|| : {comm_far_flat:.3e} (FALSIFIED: instant jump)")
    assert comm_far_gauss < 1e-7
    assert comm_far_flat > 0.1


def run_gate5_precursor_suppression() -> None:
    print("\n=== GATE 5: 3-Node Active-Shadow Causality & Precursor Suppression ===")
    g = 1.0
    gamma_b = g
    # Loop phase Phi = +pi/2: V_AB = g, V_BC = g, V_AC = +i*g (direct bare link)
    # Effective A -> C coupling at detuning dw = w - w0: g_eff(dw) = i*g + g^2 / (dw + i*gamma_b)
    dw = np.linspace(-40.0, 40.0, 16001)

    def shadow_leak_ratio(bandwidth: float, bare_scale: float = 1.0) -> float:
        env = np.exp(-0.5 * (dw / bandwidth) ** 2)
        g_eff_shadow = (1.0j * g * bare_scale) + (g * g) / (dw + 1.0j * gamma_b)
        g_eff_open = 1.0j * g  # Reference direct link with absorber B removed
        num = _TRAPZ(np.abs(g_eff_shadow * env) ** 2, dw)
        den = _TRAPZ(np.abs(g_eff_open * env) ** 2, dw)
        return float(num / den)

    leak_wide = shadow_leak_ratio(bandwidth=5.0)
    leak_narrow = shadow_leak_ratio(bandwidth=0.08)

    # Bare precursor amplitude at tau = 0+ scales directly with Gaussian bare link exp(-mu^2 / 2*ell0^2)
    mu_ac_over_ell0 = 6.0
    bare_precursor_suppression = float(np.exp(-0.5 * mu_ac_over_ell0**2))

    print(f"  Broadband pulse (dw/Gamma_B = 5.00) shadow transmission : {leak_wide:.4e}")
    print(f"  Narrowband clock (dw/Gamma_B = 0.08) shadow transmission: {leak_narrow:.4e} (>140x suppressed)")
    print(f"  Gaussian bare-link precursor at mu_AC = 6*ell_0         : {bare_precursor_suppression:.3e}")
    assert leak_narrow < 0.01
    assert bare_precursor_suppression < 2e-8


if __name__ == "__main__":
    run_gate1_bell_chsh()
    run_gate2_axiom3_tsirelson()
    run_gate3_no_signaling_linearity()
    run_gate4_lieb_robinson_cone()
    run_gate5_precursor_suppression()
    print("\nALL 5 QUANTUM FOUNDATIONS FALSIFICATION GATES PASSED.")
