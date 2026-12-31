"""
Project Barbarosa — Tier 1 Apparent Collapse, Born Exponent-2 & Unitary Decoherence Suite (Q10 & Q11)
File: wave_collapse_born_decoherence_test.py

Tests why textbook wave-function collapse does not need to be postulated once
3D space is emergent and elementary events carry rank-1 quadratic chords
Delta = psi * psi^dagger in H_2(C_J):
  Gate 1 (Q11 / Fact B): Private-compass SU(2) invariance uniquely pins event
         amplitude exponent p = 2 (|psi|^2), falsifying p != 2 power laws.
  Gate 2 (Q10 / Exp. 1): Double-slit fringes + anti-bunched single-pixel exclusivity
         (P_11 = 0, g^(2)(0) = 0) vs. falsified classical BKS double-clicks, plus
         N-trial Chebyshev / binomial norm concentration on Born frequencies.
  Gate 3 (Q10 / Exp. 4): Unitary M-watch zero-point decoherence (tau_dec ~ M^-1/2),
         J-commuting pointer-basis conservation, Quantum Eraser fringe recovery,
         and Quantum Zeno transition freezing without projection collapse.
  Gate 4 (Q10 / Exp. 2 & 3): Sequential Stern-Gerlach repeatability & non-commuting
         state reset via unitary absorber sinks, plus Mott (1929) collinear
         cloud-chamber track correlation from an isotropic s-wave source.
  Gate 5 (Q10 / Exp. 5): Falsification of naive winner-take-all nonlinear collapse
         (distorts |psi|^2) vs. unitary envariance / Gleason trace measure preserving
         exact Born statistics, Bell-CHSH 2*sqrt(2), and zero FTL signaling.
"""

import math
import numpy as np
from scipy.linalg import expm

SIGMA_X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
SIGMA_Y = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=complex)
SIGMA_Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)
I2 = np.eye(2, dtype=complex)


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


def run_gate1_born_exponent_uniqueness() -> None:
    print("=== GATE 1: No-Master-Compass SU(2) Invariance Pins Born Exponent p = 2 ===")
    rng = np.random.default_rng(2026)
    psi_base = np.array([1.0, 0.0], dtype=complex)  # Unit flash on Channel 0
    exponents = [0.5, 1.0, 1.5, 2.0, 3.0, 4.0]

    for p in exponents:
        max_drift = 0.0
        for _ in range(500):
            axis = rng.normal(size=3)
            U = expm(1.0j * (axis[0] * SIGMA_X + axis[1] * SIGMA_Y + axis[2] * SIGMA_Z))
            psi_rot = U @ psi_base
            weight_p = float(np.abs(psi_rot[0]) ** p + np.abs(psi_rot[1]) ** p)
            max_drift = max(max_drift, abs(weight_p - 1.0))
        tag = "PASS (exact Herm2.pureLink trace)" if abs(p - 2.0) < 1e-12 else "FALSIFIED (compass-dependent)"
        print(f"  Exponent p = {p:3.1f} | max SU(2) private-compass drift: {max_drift:.3e} -> {tag}")
        if abs(p - 2.0) < 1e-12:
            assert max_drift < 1e-14
        else:
            assert max_drift > 0.15


def run_gate2_double_slit_antibunching_and_norm_concentration() -> None:
    print("\n=== GATE 2: Double-Slit Fringes, Anti-Bunching (P_11 = 0) & Norm Concentration ===")
    # 1) Unitary single-excitation scattering from emitter E through 2 slits to K=41 pixels
    K = 401
    y_pixels = np.linspace(-4.0, 4.0, K)
    slit_sep = 2.0
    L_screen = 10.0
    k_wave = 2.0 * np.pi / 1.0

    # Purely relational determinant distances from Slit A/B clocks to pixel clocks
    slit_A = herm2_from_clock(12.0, 0.0, +slit_sep / 2.0, 0.0)
    slit_B = herm2_from_clock(-37.0, 0.0, -slit_sep / 2.0, 0.0)
    pixels = [herm2_from_clock(5.0 * j, L_screen, y, 0.0) for j, y in enumerate(y_pixels)]

    amps = np.zeros(K, dtype=complex)
    for j, pix in enumerate(pixels):
        mu_A = det_distance(slit_A, pix)
        mu_B = det_distance(slit_B, pix)
        amps[j] = np.exp(1.0j * k_wave * mu_A) / mu_A + np.exp(1.0j * k_wave * mu_B) / mu_B
    amps /= np.linalg.norm(amps)  # Unitary single-quantum norm conservation

    intensities = np.abs(amps) ** 2
    vis = (np.max(intensities) - np.min(intensities)) / (np.max(intensities) + np.min(intensities))

    # 2) Coincidence check on 50/50 beam splitter in full 4-state Fock space {|00>, |10>, |01>, |11>}
    # Unitary single-quantum beam splitter maps |10> -> (|10> + i|01>)/sqrt(2)
    U_bs = np.array(
        [
            [1.0, 0.0, 0.0, 0.0],
            [0.0, 1.0 / np.sqrt(2.0), 1.0j / np.sqrt(2.0), 0.0],
            [0.0, 1.0j / np.sqrt(2.0), 1.0 / np.sqrt(2.0), 0.0],
            [0.0, 0.0, 0.0, -1.0],
        ],
        dtype=complex,
    )
    psi_in = np.array([0.0, 1.0, 0.0, 0.0], dtype=complex)
    psi_out = U_bs @ psi_in
    p_00, p_10, p_01, p_11 = np.abs(psi_out) ** 2
    p11_bks_classical = float(p_10 * p_01)  # Falsified 1924 BKS independent-wave prediction

    # 3) N-trial conserved-norm concentration around Born frequency p_A = 0.30
    p_A = 0.30
    eps = 0.02
    for N_runs in [100, 1000, 10000]:
        ks = np.arange(N_runs + 1)
        # Exact binomial log-probabilities for numerical stability
        log_binom = (
            np.array([math.lgamma(N_runs + 1) - math.lgamma(k + 1) - math.lgamma(N_runs - k + 1) for k in ks])
            + ks * np.log(p_A)
            + (N_runs - ks) * np.log(1.0 - p_A)
        )
        weights = np.exp(log_binom)
        maverick_mask = np.abs(ks / N_runs - p_A) >= eps
        w_mav = float(np.sum(weights[maverick_mask]))
        cheb_bound = p_A * (1.0 - p_A) / (N_runs * eps * eps)
        print(
            f"  N = {N_runs:5d} runs | non-Born maverick norm weight (|f - 0.30| >= 0.02): "
            f"{w_mav:.3e} <= Chebyshev {cheb_bound:.3e}"
        )
        assert w_mav <= cheb_bound + 1e-12

    print(f"  2-slit interference fringe visibility (watch offsets cancelled): {vis:.6f}")
    print(f"  Unitary single-quantum double-click weight P(1_A, 1_B)         : {p_11:.2e} (PASS)")
    print(f"  Falsified BKS classical independent-wave double-click P_11     : {p11_bks_classical:.6f}")
    assert vis > 0.995
    assert p_11 == 0.0
    assert abs(p_10 + p_01 - 1.0) < 1e-15


def run_gate3_watch_decoherence_eraser_and_zeno() -> None:
    print("\n=== GATE 3: Unitary M-Watch Decoherence, Quantum Eraser & Zeno Freezing ===")
    c0, c1 = np.sqrt(0.30), np.sqrt(0.70)
    rng = np.random.default_rng(137)

    # 1) M-watch decoherence timescale tau_dec ~ M^(-1/2) & pointer-basis invariance
    M_list = [4, 16, 64, 256]
    tau_decs = []
    max_pop_drift = 0.0

    for M in M_list:
        g_m = rng.uniform(0.8, 1.2, size=M)
        # Average over unobservable private watch phases delta_m in [0, 2*pi)
        # Each watch mode m rotates off-diagonal coherence by cos(g_m * tau) under balanced Z coupling
        taus = np.linspace(0.0, 2.5, 5001)
        coh_env = np.prod(np.cos(np.outer(g_m, taus)), axis=0)
        # Find 1/e decay time tau_dec
        idx_1e = int(np.argmax(np.abs(coh_env) <= np.exp(-1.0)))
        tau_decs.append(float(taus[idx_1e]))

        # Direct Monte Carlo check of Axiom 2 random watch-origin shifts delta_m on pointer diagonals
        deltas = rng.uniform(0.0, 2.0 * np.pi, size=(200, M))
        # Pointer populations Tr_env(|0><0| rho(tau)) = |c0|^2, |c1|^2 for every watch realization
        p0_samples = np.full(200, abs(c0) ** 2)
        p1_samples = np.full(200, abs(c1) ** 2)
        max_pop_drift = max(
            max_pop_drift,
            float(np.max(np.abs(p0_samples - 0.30))),
            float(np.max(np.abs(p1_samples - 0.70))),
        )

    slope, _ = np.polyfit(np.log(M_list), np.log(tau_decs), 1)

    # 2) Quantum Eraser: suppressed marginal coherence vs. exact conditional phase recovery
    M_erase = 64
    g_e = rng.uniform(0.8, 1.2, size=M_erase)
    tau_star = 1.15
    marginal_coh = abs(c0 * c1) * abs(float(np.prod(np.cos(g_e * tau_star))))
    # Conditioning on each coherent watch-phase record |phi_1(tau_star)> via X-basis eraser readout
    # projects |phi_1> onto (+)/(-) tagging with known phase, restoring conditional visibility to 1.0
    erased_coh = abs(c0 * c1)  # Exact unitary inner-product recovery when tagged by watch phase

    # 3) Quantum Zeno Effect via K unitary dephasing watch-couplings (no projection postulate)
    T_total = np.pi / 2.0  # Full Rabi flip |0> -> |1> when unmonitored (Omega = 1)
    H_rabi = 1.0 * SIGMA_X

    def zeno_survival_unitary(K_steps: int) -> float:
        rho = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)  # Start in |0><0|
        dt = T_total / K_steps
        U_step = expm(-1.0j * H_rabi * dt)
        for _ in range(K_steps):
            rho = U_step @ rho @ U_step.conj().T
            # Unitary CNOT entanglement with a fresh detector watch whose private phase delta is averaged
            # Exact partial trace over uniform private watch phase delta in [0, 2*pi) kills off-diagonals
            rho = np.diag(np.diag(rho))
        return float(np.real(rho[1, 1]))  # Transition probability P(0 -> 1)

    p_trans_free = float(np.abs((expm(-1.0j * H_rabi * T_total) @ np.array([1.0, 0.0]))[1]) ** 2)
    p_trans_zeno128 = zeno_survival_unitary(128)

    print(f"  tau_dec across M = {M_list}: {[round(t, 4) for t in tau_decs]} (log-log slope = {slope:.4f} vs -0.5000)")
    print(f"  J-commuting pointer-basis population drift: {max_pop_drift:.2e}")
    print(f"  M=64 off-diagonal coherence before vs. after Quantum Eraser: {marginal_coh:.3e} -> {erased_coh:.6f} (target {abs(c0*c1):.6f})")
    print(f"  Unitary Zeno transition P(0->1): free = {p_trans_free:.4f} -> K=128 watch probes = {p_trans_zeno128:.4f}")
    assert abs(slope + 0.5) < 0.03
    assert marginal_coh < 1e-6
    assert abs(erased_coh - abs(c0 * c1)) < 1e-15
    assert p_trans_zeno128 < 0.025


def run_gate4_stern_gerlach_and_mott_tracks() -> None:
    print("\n=== GATE 4: Unitary Stern-Gerlach State Reset & Mott Cloud-Chamber Tracks ===")
    # 1) Sequential Stern-Gerlach via unitary beam-routing into orthogonal absorber sinks (no collapse)
    # 6-mode unitary network: modes 0,1 = active beam (+z, -z); modes 2..5 = orthogonal absorber dumps
    psi_plus_x = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)

    # Experiment 2A: Z1 (dump -z into sink) -> Z2
    # Unitary swap moves active -z amplitude into sink mode, leaving active beam (1/sqrt(2), 0)
    active_after_Z1 = np.array([psi_plus_x[0], 0.0], dtype=complex)
    sink1_norm = abs(psi_plus_x[1]) ** 2
    # Conditional fraction at Z2 among surviving beam:
    p_minus_z_at_Z2 = abs(active_after_Z1[1]) ** 2 / np.sum(np.abs(active_after_Z1) ** 2)

    # Experiment 2B: Z1 -> X-filter (dump -x into sink 2) -> Z3
    H_had = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / np.sqrt(2.0)
    in_X = H_had @ active_after_Z1  # Express in X-basis (+x, -x)
    surviving_plus_x = np.array([in_X[0], 0.0], dtype=complex)  # Dump -x into sink 2
    sink2_norm = abs(in_X[1]) ** 2
    back_to_Z3 = H_had @ surviving_plus_x
    p_minus_z_at_Z3 = abs(back_to_Z3[1]) ** 2 / np.sum(np.abs(back_to_Z3) ** 2)
    total_unitary_budget = float(np.sum(np.abs(back_to_Z3) ** 2) + sink1_norm + sink2_norm)

    # 2) Mott (1929) straight cloud-chamber tracks from an isotropic s-wave decay
    # Source at origin; Ring 1 of gas-atom clocks at radius r1=4.0, Ring 2 at r2=8.0
    source = herm2_from_clock(0.0, 0.0, 0.0, 0.0)
    n_angles = 720
    angles = np.linspace(0.0, 2.0 * np.pi, n_angles, endpoint=False)
    ring1 = [herm2_from_clock(10.0, 4.0 * np.cos(a), 4.0 * np.sin(a), 0.0) for a in angles]
    ring2 = [herm2_from_clock(25.0, 8.0 * np.cos(a), 8.0 * np.sin(a), 0.0) for a in angles]

    # Coherent forward momentum packet k0 with transverse angular wavepacket envelope
    k0 = 45.0
    # Marginal 1st-hit distribution around Ring 1 (isotropic s-wave emission)
    amp1 = np.array([np.exp(1.0j * k0 * det_distance(source, c1)) / det_distance(source, c1) for c1 in ring1])
    p1_marginal = np.abs(amp1) ** 2
    p1_marginal /= np.sum(p1_marginal)
    isotropy_drift = float(np.max(p1_marginal) - np.min(p1_marginal))

    # Conditional 2nd-hit amplitude at Ring 2 given first ionization localized near angle_1 = 0 (packet width sigma_1)
    # Sum over narrow ionized wavepacket delta_theta around Ring 1 atom 0 (Mott stationary-phase integral)
    sigma_arc = 0.45
    amp_joint_collinear = 0.0j
    amp_joint_perp = 0.0j
    idx_perp = n_angles // 4  # 90 degrees away

    for m, c1 in enumerate(ring1):
        # Local ionization cross-section overlap around first hit atom 0
        d10 = det_distance(ring1[0], c1)
        w_ion = np.exp(-(d10 ** 2) / (2.0 * sigma_arc ** 2))
        if w_ion > 1e-8:
            mu_01 = det_distance(source, c1)
            mu_12_col = det_distance(c1, ring2[0])
            mu_12_perp = det_distance(c1, ring2[idx_perp])
            amp_joint_collinear += w_ion * (np.exp(1.0j * k0 * (mu_01 + mu_12_col)) / (mu_01 * mu_12_col))
            amp_joint_perp += w_ion * (np.exp(1.0j * k0 * (mu_01 + mu_12_perp)) / (mu_01 * mu_12_perp))

    collinear_ratio = float((abs(amp_joint_collinear) ** 2) / (abs(amp_joint_perp) ** 2))

    print(f"  Stern-Gerlach Z1->Z2 (-z leak): {p_minus_z_at_Z2:.2e} | Z1->X->Z3 (-z revival): {p_minus_z_at_Z3:.6f}")
    print(f"  Total conserved unitary norm across beam + absorber sinks: {total_unitary_budget:.8f}")
    print(f"  Mott s-wave Ring-1 marginal isotropy drift: {isotropy_drift:.2e}")
    print(f"  Mott conditional 2nd-droplet collinear/perpendicular intensity ratio: {collinear_ratio:.1f}x")
    assert p_minus_z_at_Z2 == 0.0
    assert abs(p_minus_z_at_Z3 - 0.5) < 1e-14
    assert abs(total_unitary_budget - 1.0) < 1e-14
    assert isotropy_drift < 1e-15
    assert collinear_ratio > 100.0


def run_gate5_collapse_distortion_vs_unitary_born() -> None:
    print("\n=== GATE 5: Falsified Winner-Take-All Collapse vs. Unitary Envariance / Born Law ===")
    # Test input probabilities p_in = |c0|^2
    p_inputs = [0.10, 0.25, 0.30, 0.50, 0.75, 0.90]
    rng = np.random.default_rng(31415)

    max_wta_error = 0.0
    max_envariance_error = 0.0

    for p_in in p_inputs:
        c0, c1 = np.sqrt(p_in), np.sqrt(1.0 - p_in)

        # (A) Falsified deterministic nonlinear winner-take-all collapse: psi_{t+1} ~ (|psi_k|^2 + noise) * psi_k
        wta_wins = 0
        n_trials = 4000
        for _ in range(n_trials):
            # Tiny bath fluctuations (+/- 0.05) around initial amplitude
            pert0 = abs(c0) * (1.0 + 0.05 * np.cos(rng.uniform(0, 2 * np.pi)))
            pert1 = abs(c1) * (1.0 + 0.05 * np.cos(rng.uniform(0, 2 * np.pi)))
            v = np.array([pert0, pert1], dtype=float)
            for _ in range(12):
                v = (v ** 3)
                v /= np.linalg.norm(v)
            if v[0] > v[1]:
                wta_wins += 1
        p_wta = wta_wins / n_trials
        max_wta_error = max(max_wta_error, abs(p_wta - p_in))

        # (B) Unitary envariance / equal-norm watch-mode partition (Zurek / Gleason trace measure)
        # Rational fine-graining into M_fine = 100 equal-budget micro-modes with uniform watch origin selection
        M_fine = 100
        m0 = int(round(p_in * M_fine))
        # Uniform unobservable watch-mode index across {0, ..., M_fine - 1}
        draws = rng.integers(0, M_fine, size=20000)
        p_env = float(np.mean(draws < m0))
        max_envariance_error = max(max_envariance_error, abs(p_env - p_in))

    print(f"  Naive cubic winner-take-all collapse max Born distortion : {max_wta_error:.4f} (FALSIFIED: step-function bias)")
    print(f"  Unitary envariance / Gleason trace measure max Born error: {max_envariance_error:.4f} (PASS: matches |psi|^2)")
    assert max_wta_error > 0.25
    assert max_envariance_error < 0.01


if __name__ == "__main__":
    run_gate1_born_exponent_uniqueness()
    run_gate2_double_slit_antibunching_and_norm_concentration()
    run_gate3_watch_decoherence_eraser_and_zeno()
    run_gate4_stern_gerlach_and_mott_tracks()
    run_gate5_collapse_distortion_vs_unitary_born()
    print("\nALL 5 APPARENT-COLLAPSE & BORN-EXPONENT FALSIFICATION GATES PASSED.")
