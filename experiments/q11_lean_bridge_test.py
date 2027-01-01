"""
Project Barbarosa — Q11 Companion Bridge Test
Maps directly to pure Lean 4 core draft:
  formal/proposals/2027-01-01/Q11_QuantumMeasurementGap.lean

Tests (exact integer arithmetic mirroring Lean 4 Core + floating-point phase sweep):
  1. Multiplicativity of Gaussian-integer normSq and exact two-path interference identity.
  2. Concrete witnesses: constructive (4), destructive (0), and quadrature zero cross-term (2).
  3. Herm2 pureLink trace = |psi0|^2 + |psi1|^2 and null boundary det(pureLink) = 0.
  4. Exact global U(1) watch-phase invariance across all 4 Gaussian unit phases {1, -1, J, -J}
     plus continuous U(1) floating-point sweep across 500 random angles.
  5. Clock-origin dephasing kills off-diagonals while preserving diagonal pointer populations.
  6. Honest negative control / measurement boundary:
     - Dephasing equal superposition (det=0) yields mixed state (det=4 > 0), NOT rank-1 outcome.
     - Continuous phase averaging over M random private watch offsets yields residual
       off-diagonal coherence ~ O(1/sqrt(M)) (finite-sample fluctuation, not exact 0).
"""

import cmath
import math
import random


def c_add(z: tuple[int, int], w: tuple[int, int]) -> tuple[int, int]:
    return (z[0] + w[0], z[1] + w[1])


def c_mul(z: tuple[int, int], w: tuple[int, int]) -> tuple[int, int]:
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def c_conj(z: tuple[int, int]) -> tuple[int, int]:
    return (z[0], -z[1])


def c_norm_sq(z: tuple[int, int]) -> int:
    return z[0] * z[0] + z[1] * z[1]


def pure_link(p0: tuple[int, int], p1: tuple[int, int]) -> tuple[int, int, int, int]:
    c = c_mul(p0, c_conj(p1))
    return (c_norm_sq(p0), c_norm_sq(p1), c[0], c[1])


def h_trace(m: tuple[int, int, int, int]) -> int:
    return m[0] + m[1]


def h_det(m: tuple[int, int, int, int]) -> int:
    return m[0] * m[1] - (m[2] * m[2] + m[3] * m[3])


def clock_phase_flip(m: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (m[0], m[1], -m[2], -m[3])


def decohere_sum(m: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    f = clock_phase_flip(m)
    return (m[0] + f[0], m[1] + f[1], m[2] + f[2], m[3] + f[3])


def main() -> None:
    rng = random.Random(2027010111)
    n_trials = 500
    gauss_units = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    norm_mul_ok = 0
    interf_ok = 0
    quad_orth_ok = 0
    det_zero_ok = 0
    phase_inv_ok = 0
    decohere_ok = 0
    max_cont_phase_drift = 0.0

    for _ in range(n_trials):
        p1 = (rng.randint(-500, 500), rng.randint(-500, 500))
        p2 = (rng.randint(-500, 500), rng.randint(-500, 500))

        # 1. Multiplicativity
        if c_norm_sq(c_mul(p1, p2)) == c_norm_sq(p1) * c_norm_sq(p2):
            norm_mul_ok += 1

        # 2. Exact two-path interference identity
        lhs = c_norm_sq(c_add(p1, p2))
        cross = c_mul(p1, c_conj(p2))[0]
        rhs = c_norm_sq(p1) + c_norm_sq(p2) + 2 * cross
        if lhs == rhs:
            interf_ok += 1

        # 3. Real vs imaginary quadrature orthogonality
        a, b = rng.randint(-500, 500), rng.randint(-500, 500)
        if c_mul((a, 0), c_conj((0, b)))[0] == 0:
            quad_orth_ok += 1

        # 4. Herm2 pureLink trace & null determinant
        m = pure_link(p1, p2)
        if h_trace(m) == c_norm_sq(p1) + c_norm_sq(p2) and h_det(m) == 0:
            det_zero_ok += 1

        # 5. Exact unit phase invariance over {1, -1, J, -J}
        if all(pure_link(c_mul(u, p1), c_mul(u, p2)) == m for u in gauss_units):
            phase_inv_ok += 1

        # 6. Continuous U(1) phase invariance check (floating point)
        theta = rng.uniform(-1000.0, 1000.0)
        u_c = cmath.exp(1j * theta)
        z0 = complex(p1[0], p1[1])
        z1 = complex(p2[0], p2[1])
        c_orig = z0 * z1.conjugate()
        c_rot = (u_c * z0) * (u_c * z1).conjugate()
        max_cont_phase_drift = max(max_cont_phase_drift, abs(c_rot - c_orig))

        # 7. Clock-origin dephasing kills coherence & preserves pointer populations
        avg = decohere_sum(m)
        if avg == (2 * m[0], 2 * m[1], 0, 0):
            decohere_ok += 1

    # Exact canonical witnesses
    w_constr = c_norm_sq(c_add((1, 0), (1, 0))) == 4
    w_destr = c_norm_sq(c_add((1, 0), (-1, 0))) == 0
    w_quad = (
        c_norm_sq(c_add((1, 0), (0, 1))) == 2
        and c_mul((1, 0), c_conj((0, 1)))[0] == 0
    )

    # Honest negative control 1: decohered equal superposition is mixed (det = 4 > 0)
    pure_eq = pure_link((1, 0), (1, 0))
    mixed_eq = decohere_sum(pure_eq)
    neg_not_rank1 = (h_det(pure_eq) == 0 and mixed_eq == (2, 2, 0, 0) and h_det(mixed_eq) == 4)

    # Honest negative control 2: finite-sample clock-origin dephasing residual ~ O(1/sqrt(M))
    residuals = {}
    for M in (10, 100, 1000):
        cohs = [cmath.exp(2j * rng.uniform(0.0, math.pi)) for _ in range(M)]
        residuals[M] = abs(sum(cohs) / M)

    print("=== Q11 Lean Bridge Test (Two-Path Interference & Measurement Boundary) ===")
    print(f"Trials: {n_trials}")
    print(f"normSq_mul_ok: {norm_mul_ok}/{n_trials}")
    print(f"two_path_interference_ok: {interf_ok}/{n_trials}")
    print(f"quadrature_orth_ok: {quad_orth_ok}/{n_trials}")
    print(f"pureLink_det_zero_ok: {det_zero_ok}/{n_trials}")
    print(f"gauss_unit_phase_inv_ok: {phase_inv_ok}/{n_trials}")
    print(f"continuous_u1_max_drift: {max_cont_phase_drift:.3e}")
    print(f"clock_dephase_kills_coh_ok: {decohere_ok}/{n_trials}")
    print(f"witness_constructive_4: {w_constr}")
    print(f"witness_destructive_0: {w_destr}")
    print(f"witness_quadrature_2: {w_quad}")
    print(f"neg_control_mixed_det_4: {neg_not_rank1}")
    print(
        "neg_control_finite_M_coherence_residual: "
        f"M=10 -> {residuals[10]:.4f}, M=100 -> {residuals[100]:.4f}, M=1000 -> {residuals[1000]:.4f}"
    )

    all_pass = (
        norm_mul_ok == n_trials
        and interf_ok == n_trials
        and quad_orth_ok == n_trials
        and det_zero_ok == n_trials
        and phase_inv_ok == n_trials
        and decohere_ok == n_trials
        and w_constr
        and w_destr
        and w_quad
        and neg_not_rank1
    )
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
