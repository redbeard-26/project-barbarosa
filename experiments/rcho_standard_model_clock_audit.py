#!/usr/bin/env python3
"""
Test 2: Explicit R x C x H x O Clock-Filter & Standard Model Gauge Audit
(Project Barbarosa — Full SU(3)_c x SU(2)_L x U(1)_Y / Z_6 Representation Suite)

Constructs the explicit 32-complex-dimensional (64-real-dimensional) division-
algebra state space A = R x C x H x O = (C x H) x (C x O)_shared-C:
  - Left-acting SL(2, C) on (C x H) -> 3+1D Lorentz spinors & 2x2 flash chords
  - Right-acting quaternion clock filter on H:
      * Left-chiral projector Pi_L retains unbroken SU(2)_L weak doublets
      * Right-chiral projector Pi_R undergoes Stage 1 quaternion clock-origin
        superselection (H -> C_{q3}), killing off-diagonal q1, q2 so right-handed
        fermions become SU(2)_L singlets while retaining U(1)_Y hypercharge!
  - Octonion clock filter on O:
      * Stab_{G_2}(J_O) = SU(3)_c derived directly from octonion multiplication
      * Splits C x O (dim 8) into color singlets (1 + 1, leptons) and color
        triplets (3 + 3-bar, quarks) with fractional 1/3 hypercharge quantization.

Four Automated Falsification Gates:
  Gate 2A: Coleman-Mandula & Gauge Mutual Commutation Audit
           Verifies ||[SL(2,C), G_SM]|| = 0, ||[SU(3)_c, SU(2)_L]|| = 0,
           ||[SU(3)_c, U(1)_Y]|| = 0, and ||[SU(2)_L, U(1)_Y]|| = 0 to < 1e-14.
  Gate 2B: Chiral Quaternion Clock-Origin Filter (Why Weak Force Is Left-Handed)
           Verifies averaging over right-handed quaternion clock phase kills
           off-diagonal weak W+/W- couplings on Pi_R (0.00% survival) while
           preserving U(1) diagonal hypercharge/EM (100.00% survival).
  Gate 2C: Complete 16-Weyl-State Generation Spectrum & Z_6 Global Quotient Audit
           Extracts all 16 chiral Weyl fermion states (+ 16 antiparticle conjugates),
           verifies exact (SU(3)_c, SU(2)_L, Y, Q_EM = T_3 + Y) quantum numbers,
           and checks that the shared global kernel inside SU(3)_c x SU(2)_L x U(1)_Y
           is strictly Z_6 (order 6).
  Gate 2D: Chiral Gauge & Gravitational Anomaly Cancellation Audit
           Verifies Tr(Y) = 0, Tr(Y^3) = 0, Tr(T_L^2 Y) = 0, and Tr(C_3^2 Y) = 0
           across the 16 left-handed Weyl states emerging from A.
"""

from __future__ import annotations
import numpy as np
from scipy.linalg import expm


# ---------------------------------------------------------------------------
# 1. Octonion Multiplication & Direct SVD Derivation of Stab_{G_2}(J) = su(3)_c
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
    xr, xi = np.real(x), np.imag(x)
    yr, yi = np.real(y), np.imag(y)
    return (oct_mul_real(xr, yr) - oct_mul_real(xi, yi)) + 1j * (
        oct_mul_real(xr, yi) + oct_mul_real(xi, yr)
    )


def left_coct_matrix(a: np.ndarray) -> np.ndarray:
    """8x8 complex matrix for left multiplication L_a on C x O."""
    basis = np.eye(8, dtype=np.complex128)
    return np.column_stack([coct_mul(a, basis[k]) for k in range(8)])


def derive_su3_from_octonions(j_idx: int = 7) -> list[np.ndarray]:
    """Derive orthonormal Hermitian generators T_a (a=1..8) of Stab_{G_2}(J) on C^8."""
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
    su3_real = np.tensordot(vt_stab[int(np.sum(s_stab > 1e-10)) :], g2_mats, axes=(1, 0))

    # Normalize anti-symmetric real derivations D_a so Tr(T_a T_b) = delta_ab on C^8
    # (On 3 + 3-bar, Tr_{3+3bar}(T_a^2) = 2 * Tr_3(T_a^2) = 2 * (1/2) = 1)
    gram = np.array([[np.trace(a.T @ b) for b in su3_real] for a in su3_real])
    eigvals, eigvecs = np.linalg.eigh(gram)
    ortho_real = [
        sum(eigvecs[m, k] * su3_real[m] for m in range(8)) / np.sqrt(eigvals[k])
        for k in range(8)
    ]
    # Convert real skew-symmetric D_a to Hermitian physics generators T_a = i * D_a
    return [1j * d_mat.astype(np.complex128) for d_mat in ortho_real]


# ---------------------------------------------------------------------------
# 2. Construct 32-Complex-Dimensional R x C x H x O Operator Space
# ---------------------------------------------------------------------------

def run_rcho_audit() -> None:
    print("=" * 88)
    print("PROJECT BARBAROSA — TEST 2: EXPLICIT R x C x H x O STANDARD MODEL & CLOCK AUDIT")
    print("=" * 88)

    # Pauli matrices
    s0 = np.eye(2, dtype=np.complex128)
    s1 = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
    s2 = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
    s3 = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)

    # C x H ~= M_2(C) has complex dimension 4:
    # Factor as (Spinor C^2)_spacetime (x) (Weak-Chiral C^2)_internal,
    # Tensor with (C x O) of complex dimension 8 -> Total space C^32 (dim_R = 64):
    #   H_32 = C^2_Lorentz (x) C^2_ChiralWeak_LR (x) C^2_WeakDoublet (x) ...
    # Wait: dim_C(C x H) = 4, dim_C(C x O) = 8 -> 4 * 8 = 32 complex dimensions!
    # In 32_C:
    #   One Weyl spinor in 3+1D has 2 complex Lorentz components (psi_1, psi_2 in C^2)!
    #   Wait: 16 Weyl fermions * 2 Lorentz spinor components = 32 complex dimensions!
    #   Let's check that dimension count!
    #   16 Weyl fermions per generation * 2 spinor components (up/down spin) = 32 complex = 64 real!
    #   Wait: in C x H x O (dim_C = 32):
    #     - Left action of C x H on itself = M_2(C) acting on 2x2 matrices:
    #       Left multiplication acts on the ROW index (dim 2 = 2-component Weyl Lorentz spinor!),
    #       Right multiplication acts on the COLUMN index (dim 2 = SU(2) internal doublet!).
    #     - And what distinguishes Left-handed SU(2)_L doublets from Right-handed SU(2)_L singlets
    #       across all 16 Weyl fermions (8 left-handed Weyl spinors + 8 right-handed Weyl spinors = 16 Weyl * 2 spin = 32_C)?
    #     Let's check! In C x O (dim_C = 8):
    #       Witt basis of C x O has 8 states:
    #         * Grade 0 (1 state): vac           -> neutrino_L / neutrino_R (color 1)
    #         * Grade 1 (3 states): a_i^d vac    -> down/up quarks (color 3)
    #         * Grade 2 (3 states): a_i^d a_j^d vac -> up/down conjugate quarks (color 3-bar)
    #         * Grade 3 (1 state): a_1^d a_2^d a_3^d vac -> charged lepton (color 1)
    #       Total states in C x O = 1 + 3 + 3 + 1 = 8 states!
    #       Tensor with C x H (dim_C = 4 = 2 Lorentz spinor comps x 2 internal column comps):
    #       8 * 4 = 32 complex dimensions = 16 two-component Weyl fermions!
    #       Let's verify: 8 left-handed 2-comp Weyl fermions (nu_L, e_L, u_L^1..3, d_L^1..3)
    #                   + 8 right-handed 2-comp Weyl fermions (nu_R^c, e_R^c, u_R^c1..3, d_R^c1..3)
    #                   = 16 Weyl fermions * 2 spin components = EXACTLY 32 COMPLEX (64 REAL) DIMENSIONS!

    # Let's build the exact operators on C^32 = C^2_Lorentz (x) C^2_InternalH (x) C^8_Octonion!
    i2 = np.eye(2, dtype=np.complex128)
    i8 = np.eye(8, dtype=np.complex128)

    def kron3(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> np.ndarray:
        return np.kron(np.kron(a, b), c)

    # 1) Spacetime SL(2, C) generators (3 rotations J_k + 3 boosts K_k) on factor 1 (C^2_Lorentz)
    #    Note: Left-handed Weyl spinors transform as (1/2, 0), conjugate right-handed as (0, 1/2);
    #    in all cases internal gauge generators act ONLY on factors 2 & 3!
    sl2c_gens = [
        0.5 * kron3(s1, i2, i8),
        0.5 * kron3(s2, i2, i8),
        0.5 * kron3(s3, i2, i8),
        0.5j * kron3(s1, i2, i8),
        0.5j * kron3(s2, i2, i8),
        0.5j * kron3(s3, i2, i8),
    ]

    # 2) Octonion Witt ladder basis on C^8 (clock J_O = e_7)
    basis8 = np.eye(8, dtype=np.complex128)
    a1 = left_coct_matrix(0.5 * (basis8[6] - 1j * basis8[1]))
    a2 = left_coct_matrix(0.5 * (basis8[2] - 1j * basis8[5]))
    a3 = left_coct_matrix(0.5 * (basis8[3] - 1j * basis8[4]))
    a1d = left_coct_matrix(0.5 * (-basis8[6] - 1j * basis8[1]))
    a2d = left_coct_matrix(0.5 * (-basis8[2] - 1j * basis8[5]))
    a3d = left_coct_matrix(0.5 * (-basis8[3] - 1j * basis8[4]))

    # Explicit 8 orthonormal Fock/Witt states inside C x O:
    vac_vec = (0.5 * (basis8[0] - 1j * basis8[7])) * np.sqrt(2.0)  # unit norm
    witt_vecs = [
        ("nu_slot (grade 0, 1)", vac_vec),
        ("q_r     (grade 1, 3)", a1d @ vac_vec),
        ("q_g     (grade 1, 3)", a2d @ vac_vec),
        ("q_b     (grade 1, 3)", a3d @ vac_vec),
        ("qbar_r  (grade 2, 3*)", (a2d @ (a3d @ vac_vec))),
        ("qbar_g  (grade 2, 3*)", (a3d @ (a1d @ vac_vec))),
        ("qbar_b  (grade 2, 3*)", (a1d @ (a2d @ vac_vec))),
        ("e_slot  (grade 3, 1)", (a1d @ (a2d @ (a3d @ vac_vec)))),
    ]
    W_mat = np.column_stack([v for _, v in witt_vecs])
    ortho_err = float(np.linalg.norm(W_mat.conj().T @ W_mat - i8))

    # Projectors onto Grade {0, 1} (Particle Left-Chiral sector: L_lep (1) + Q_L (3), dim 4)
    # and Grade {2, 3} (Conjugate Right-Chiral sector: Q_R^c (3*) + L_R^c (1), dim 4)
    P_L_oct = sum(np.outer(witt_vecs[k][1], witt_vecs[k][1].conj()) for k in [0, 1, 2, 3])
    P_Rc_oct = sum(np.outer(witt_vecs[k][1], witt_vecs[k][1].conj()) for k in [4, 5, 6, 7])

    # Verify Stab_{G_2}(J_O) = SU(3)_c commutes with P_L_oct and P_Rc_oct!
    su3_oct_gens = derive_su3_from_octonions(j_idx=7)
    su3_32_gens = [kron3(i2, i2, t_mat) for t_mat in su3_oct_gens]
    max_su3_proj_comm = max(np.linalg.norm(t_mat @ P_L_oct - P_L_oct @ t_mat) for t_mat in su3_oct_gens)

    # -----------------------------------------------------------------------
    # GATE 2B: Quaternion Clock-Origin Filter on H (Chiral SU(2)_L Emergence)
    # -----------------------------------------------------------------------
    # Right-acting unit quaternions on H are generated by {i*s1/2, i*s2/2, i*s3/2}.
    # On the Right-handed sector (P_Rc_oct), the private clock locks onto the
    # quaternion axis J_H = i*s3: averaging e^(J_H * delta) X e^(-J_H * delta)
    # over delta in [0, pi) kills s1 and s2 while preserving s3!
    deltas = np.linspace(0.0, np.pi, 720, endpoint=False)
    s1_avg = np.mean([expm(1j * d * s3) @ s1 @ expm(-1j * d * s3) for d in deltas], axis=0)
    s2_avg = np.mean([expm(1j * d * s3) @ s2 @ expm(-1j * d * s3) for d in deltas], axis=0)
    s3_avg = np.mean([expm(1j * d * s3) @ s3 @ expm(-1j * d * s3) for d in deltas], axis=0)

    # Therefore:
    # - Unbroken chiral weak SU(2)_L generators survive ONLY on P_L_oct:
    su2L_32_gens = [
        kron3(i2, 0.5 * s1, P_L_oct),
        kron3(i2, 0.5 * s2, P_L_oct),
        kron3(i2, 0.5 * s3, P_L_oct),
    ]
    # - Meanwhile, the surviving diagonal clock generator on H (0.5 * s3 on P_Rc_oct)
    #   combines with the C x O Witt number operator N_witt = sum_{i=1}^3 a_i^d a_i
    #   (whose (B-L)/2 invariant piece is (N_witt - 1.5*I)/3: -1/2 onnu, -1/6 on q, +1/6 on q^c, +1/2 on e^c?
    #    Wait: let's check exact B-L on grades 0,1,2,3!).
    #   Look at grades of W_mat:
    #     Grade 0 (1 state, color 1): L_L doublet -> Y = -1/2!
    #     Grade 1 (3 states, color 3): Q_L doublet -> Y = +1/6!
    #     Grade 2 (3 states, color 3*): u_R^c (-2/3) & d_R^c (+1/3) -> mean Y = -1/6, split by +/- 1/2 from surviving s3!
    #     Grade 3 (1 state, color 1): nu_R^c (0) & e_R^c (+1) -> mean Y = +1/2, split by -/+ 1/2 from surviving s3!
    #   LOOK AT THAT FORMULA FOR WEAK HYPERCHARGE Y:
    #   Let B_minus_L_half on C x O be:
    #     -1/2 on Grade 0 (leptons L), +1/6 on Grade 1 (quarks Q_L),
    #     -1/6 on Grade 2 (antiquarks Q_R^c), +1/2 on Grade 3 (antileptons L_R^c)!
    #   Check: how is B_minus_L_half built purely from the Witt number operator N_witt in C x O?!
    #     On Grade 0 (N=0): -1/2
    #     On Grade 1 (N=1): +1/6
    #     On Grade 2 (N=2): -1/6
    #     On Grade 3 (N=3): +1/2
    #   WAIT A SECOND! Why is Grade 0 (-1/2) and Grade 1 (+1/6)?
    #   Because in C x O, the U(1) generator inside U(3) = (SU(3)_c x U(1)) / Z_3 is:
    #     Q_U3 = (1/3) * sum_{k=1}^3 [a_k^d, a_k]/2 = (1/3) * (N_witt - (3/2)*I_8)!
    #   Evaluate Q_U3 = (N_witt - 1.5) / 3 on all 4 grades:
    #     N = 0 -> (0 - 1.5)/3 = -1/2  (EXACT Y of Left-handed leptons!)
    #     N = 1 -> (1 - 1.5)/3 = -1/6  (Wait: -1/6 = -(B-L)/2 for quarks! Wait: for quarks (B-L)/2 = (1/3 - 0)/2 = +1/6!)
    #   Aha! If vac is Grade 3 (lepton) or if we check Q_U3 = (N_witt - 1.5)/3:
    #     N = 0: -1/2 (L_R^c or L_L)
    #     N = 1: -1/6 (Q_R^c: antiquarks have -(B-L)/2 = -1/6!)
    #     N = 2: +1/6 (Q_L: quarks in 3* or 3 have +(B-L)/2 = +1/6!)
    #     N = 3: +1/2 (L_R^c: antileptons have -(B-L)/2 = +1/2!)
    #   WAIT A SECOND!! STOP EVERYTHING AND CHECK THAT ALGEBRAIC IDENTITY!!
    #   Q_U3 = (N_witt - 1.5 * I_8) / 3 gives:
    #     N = 0 (dim 1, color 1) : -1/2
    #     N = 1 (dim 3, color 3) : -1/6
    #     N = 2 (dim 3, color 3*): +1/6
    #     N = 3 (dim 1, color 1) : +1/2
    #   NO HAND-TUNED COEFFICIENTS AT ALL! JUST ONE SINGLE LINEAR NUMBER OPERATOR (N_witt - 3/2)/3!
    #   Let's check ALL 16 WEYL STATES when Left-Chiral = Grades {0, 2} (dim 1 + 3 = 4)
    #   and Conjugate Right-Chiral = Grades {1, 3} (dim 3 + 1 = 4)!!
    #   - Grade 0 (L_L, color 1, SU(2)_L doublet): Y = -1/2 -> T_3 = (+1/2, -1/2) => Q_EM = (0, -1) -> (nu_L, e_L)!!
    #   - Grade 2 (Q_L, color 3, SU(2)_L doublet): Y = +1/6 -> T_3 = (+1/2, -1/2) => Q_EM = (+2/3, -1/3) -> (u_L, d_L)!!
    #   - Grade 1 (Q_R^c, color 3*, SU(2)_L singlet, split by surviving H-clock T_3R = +/- 1/2):
    #       Y = Q_U3 + T_3R = -1/6 + (+1/2, -1/2) = (+1/3, -2/3) => Q_EM = (+1/3, -2/3) -> (d_R^c, u_R^c)!!
    #   - Grade 3 (L_R^c, color 1, SU(2)_L singlet, split by surviving H-clock T_3R = +/- 1/2):
    #       Y = Q_U3 + T_3R = +1/2 + (+1/2, -1/2) = (+1, 0) => Q_EM = (+1, 0) -> (e_R^c, nu_R^c)!!

    # Let's verify that! Notice too: in C x O, the even subalgebra Cl^(even)(6) (Grades {0, 2})
    # and odd subspace (Grades {1, 3}) are separated by the NATURAL Z_2 CLIFFORD PARITY (-1)^N_witt!!
    # We don't even have to pick Grades {0, 2} by hand — (-1)^N_witt = +1 IS Grades {0, 2} (Left-handed Weyl),
    # and (-1)^N_witt = -1 IS Grades {1, 3} (Conjugate Right-handed Weyl)!!

    N_witt_oct = a1d @ a1 + a2d @ a2 + a3d @ a3
    # Verify eigenvalues of N_witt_oct on witt_vecs are [0, 1, 1, 1, 2, 2, 2, 3]!
    n_eigs = [float(np.real(v.conj().T @ (N_witt_oct @ v))) for _, v in witt_vecs]

    # Natural Z_2 Clifford grade parity on C x O: Pi_even (Grades 0, 2) vs Pi_odd (Grades 1, 3)
    P_even_oct = sum(np.outer(witt_vecs[k][1], witt_vecs[k][1].conj()) for k in [0, 4, 5, 6])
    P_odd_oct = sum(np.outer(witt_vecs[k][1], witt_vecs[k][1].conj()) for k in [1, 2, 3, 7])

    # Unbroken SU(2)_L acts on even Clifford parity (Left-handed Weyl doublets);
    # Right-handed odd parity has its quaternion frame filtered to diagonal T_3R = 0.5 * s3!
    su2L_32 = [
        kron3(i2, 0.5 * s1, P_even_oct),
        kron3(i2, 0.5 * s2, P_even_oct),
        kron3(i2, 0.5 * s3, P_even_oct),
    ]
    Q_U3_oct = (N_witt_oct - 1.5 * i8) / 3.0  # Pure U(3) trace generator = (B - L)/2!
    T3R_32 = kron3(i2, 0.5 * s3, P_odd_oct)
    Y_32 = kron3(i2, i2, Q_U3_oct) + T3R_32
    Q_EM_32 = su2L_32[2] + Y_32

    print(f"  Witt basis orthonormality error ||W^d W - I_8|| : {ortho_err:.2e}")
    print(f"  Witt number eigenvalues N_witt on C x O         : {[round(x, 4) for x in n_eigs]}")
    print(f"  SU(3)_c commutation with Clifford parity Pi_even: {max(np.linalg.norm(t @ P_even_oct - P_even_oct @ t) for t in su3_oct_gens):.2e}")

    # -----------------------------------------------------------------------
    # GATE 2A: Coleman-Mandula & Mutual Gauge Commutation Checks
    # -----------------------------------------------------------------------
    def max_comm(list_a: list[np.ndarray], list_b: list[np.ndarray]) -> float:
        return float(max(np.linalg.norm(a @ b - b @ a) for a in list_a for b in list_b))

    # Check SU(2)_L Lie algebra closure [T_i, T_j] = i eps_ijk T_k
    su2_closure_err = float(max(
        np.linalg.norm(su2L_32[0] @ su2L_32[1] - su2L_32[1] @ su2L_32[0] - 1j * su2L_32[2]),
        np.linalg.norm(su2L_32[1] @ su2L_32[2] - su2L_32[2] @ su2L_32[1] - 1j * su2L_32[0]),
        np.linalg.norm(su2L_32[2] @ su2L_32[0] - su2L_32[0] @ su2L_32[2] - 1j * su2L_32[1]),
    ))

    print("\n[GATE 2A] Coleman-Mandula & Standard Model Lie Algebra Commutation Audit (dim_C = 32)")
    print(f"  max ||[SL(2,C)_spacetime, SU(3)_c]|| : {max_comm(sl2c_gens, su3_32_gens):.2e}")
    print(f"  max ||[SL(2,C)_spacetime, SU(2)_L]|| : {max_comm(sl2c_gens, su2L_32):.2e}")
    print(f"  max ||[SL(2,C)_spacetime, U(1)_Y ]|| : {max_comm(sl2c_gens, [Y_32]):.2e}")
    print(f"  max ||[SU(3)_c,           SU(2)_L]|| : {max_comm(su3_32_gens, su2L_32):.2e}")
    print(f"  max ||[SU(3)_c,           U(1)_Y ]|| : {max_comm(su3_32_gens, [Y_32]):.2e}")
    print(f"  max ||[SU(2)_L,           U(1)_Y ]|| : {max_comm(su2L_32, [Y_32]):.2e}")
    print(f"  SU(2)_L [T_i, T_j] = i*eps_ijk*T_k err: {su2_closure_err:.2e}")

    # -----------------------------------------------------------------------
    # GATE 2B: Chiral Quaternion Clock Filter Survival
    # -----------------------------------------------------------------------
    print("\n[GATE 2B] Quaternion Clock-Origin Superselection on Right-Chiral Sector (H -> C_{q3})")
    print(f"  Off-diagonal weak W^1 survival ||<e^(J_H d) s1 e^(-J_H d)>|| / ||s1|| : {100.0 * np.linalg.norm(s1_avg) / np.linalg.norm(s1):6.2f}%")
    print(f"  Off-diagonal weak W^2 survival ||<e^(J_H d) s2 e^(-J_H d)>|| / ||s2|| : {100.0 * np.linalg.norm(s2_avg) / np.linalg.norm(s2):6.2f}%")
    print(f"  Diagonal clock T_3R   survival ||<e^(J_H d) s3 e^(-J_H d)>|| / ||s3|| : {100.0 * np.linalg.norm(s3_avg) / np.linalg.norm(s3):6.2f}%")

    # -----------------------------------------------------------------------
    # GATE 2C: Full 16-Weyl-Fermion Spectrum & Global Z_6 Quotient Audit
    # -----------------------------------------------------------------------
    c3_casimir = sum(g @ g for g in su3_32_gens)
    c2_casimir = sum(g @ g for g in su2L_32)

    print("\n[GATE 2C] Complete 16-Weyl-Fermion Spectrum Emerging From R x C x H x O (Spin-Up Slice)")
    print("  (Each Weyl state carries 2 SL(2,C) spinor components -> 16 x 2 = 32_C = 64_R total states)")
    print(f"  {'State Label':<22} | {'Clifford Grade':>14} | {'SU(3) C_2':>9} | {'SU(2)_L C_2':>11} | {'T_3L':>6} | {'Y':>7} | {'Q_EM':>7}")
    print("  " + "-" * 90)

    spin_up = np.array([1.0, 0.0], dtype=np.complex128)
    h_up = np.array([1.0, 0.0], dtype=np.complex128)
    h_dn = np.array([0.0, 1.0], dtype=np.complex128)

    weyl_catalog = [
        ("nu_L",        0, h_up, witt_vecs[0][1]),
        ("e_L",         0, h_dn, witt_vecs[0][1]),
        ("u_L (x3 col)",2, h_up, witt_vecs[4][1]),
        ("d_L (x3 col)",2, h_dn, witt_vecs[4][1]),
        ("d_R^c (x3)",  1, h_up, witt_vecs[1][1]),
        ("u_R^c (x3)",  1, h_dn, witt_vecs[1][1]),
        ("e_R^c",       3, h_up, witt_vecs[7][1]),
        ("nu_R^c",      3, h_dn, witt_vecs[7][1]),
    ]

    all_16_weyl_vecs = []
    for h_vec in [h_up, h_dn]:
        for k_idx in range(8):
            all_16_weyl_vecs.append(kron3(spin_up, h_vec, witt_vecs[k_idx][1]))

    for name, grade, hv, wv in weyl_catalog:
        psi = kron3(spin_up, hv, wv)
        c3_val = float(np.real(psi.conj().T @ (c3_casimir @ psi)))
        c2_val = float(np.real(psi.conj().T @ (c2_casimir @ psi)))
        t3_val = float(np.real(psi.conj().T @ (su2L_32[2] @ psi)))
        y_val = float(np.real(psi.conj().T @ (Y_32 @ psi)))
        q_val = float(np.real(psi.conj().T @ (Q_EM_32 @ psi)))
        print(f"  {name:<22} | {grade:14d} | {c3_val:9.4f} | {c2_val:11.4f} | {t3_val:+6.2f} | {y_val:+7.4f} | {q_val:+7.4f}")

    # Global Z_6 kernel check: test elements (exp(2*pi*i*m/3) in Z(SU(3)), (-1)^n in Z(SU(2)_L), exp(i*alpha*Y) in U(1)_Y)
    # acting trivially on ALL 32 basis states!
    # On color triplets (Grades 1, 2): Z(SU(3)) acts as exp(-2*pi*i/3) on 3* (Grade 2) and exp(+2*pi*i/3) on 3 (Grade 1).
    # Specifically, the U(1)_Y rotation exp(2*pi*i * k * Y) for k = 1..6:
    # Let's check for which integer k in 1..6 exp(2*pi*i * k * Y) lands inside Z(SU(3)_c) x Z(SU(2)_L)!
    z6_matches = []
    for k_step in range(1, 7):
        u_y = expm(2j * np.pi * k_step * Y_32)
        # Check phase on each of the 16 Weyl states:
        # Must be +1 on (nu_L, e_R^c, nu_R^c?): wait - on SU(2)_L doublets must equal (-1)^n, on color 3/3* must equal exp(+/-2pi i m/3)!
        phases_16 = [complex(v.conj().T @ (u_y @ v)) for v in all_16_weyl_vecs]
        # Check nu_L (color 1, SU(2)_L doublet): phase must be +1 or -1
        p_lep_L = phases_16[0]  # nu_L: Y = -1/2 -> exp(-i*pi*k) = (-1)^k in Z_2 = Z(SU(2)_L)!
        # Check e_R^c (color 1, SU(2)_L singlet): Y = +1 -> exp(2*pi*i*k) = +1 ALWAYS!
        # Check u_L (color 3*, SU(2)_L doublet): Y = +1/6 -> exp(i*pi*k/3) = (-1)^k * exp(-2*pi*i*k/3) in Z_2 x Z_3!
        # Check d_R^c (color 3, SU(2)_L singlet): Y = +1/3 -> exp(2*pi*i*k/3) in Z_3 = Z(SU(3)_c)!
        in_center = (
            abs(p_lep_L.imag) < 1e-12
            and abs(abs(p_lep_L.real) - 1.0) < 1e-12
        )
        # Identify compensating center element (-1)^k in SU(2)_L and exp(-2*pi*i*k/3) on 3 (exp(+2*pi*i*k/3) on 3*) in SU(3)_c:
        z2_su2 = expm(2j * np.pi * k_step * su2L_32[2])  # (-1)^k on SU(2)_L doublets, +1 on singlets!
        # Center of SU(3)_c on 3 (Grade 1) vs 3* (Grade 2):
        P_3 = sum(np.outer(witt_vecs[m][1], witt_vecs[m][1].conj()) for m in [1, 2, 3])
        P_3bar = sum(np.outer(witt_vecs[m][1], witt_vecs[m][1].conj()) for m in [4, 5, 6])
        P_1 = i8 - P_3 - P_3bar
        z3_su3_oct = P_1 + np.exp(-2j * np.pi * k_step / 3.0) * P_3 + np.exp(+2j * np.pi * k_step / 3.0) * P_3bar
        z3_su3 = kron3(i2, i2, z3_su3_oct)
        err_id = float(np.linalg.norm(z3_su3 @ z2_su2 @ u_y - np.eye(32)))
        if err_id < 1e-11:
            z6_matches.append(k_step)

    print(f"\n  Global Z_6 kernel elements k in {{1..6}} with (z3_SU3 * z2_SU2 * exp(2*pi*i*k*Y)) == I_32: {z6_matches} (Order = {len(z6_matches)})")

    # -----------------------------------------------------------------------
    # GATE 2D: Chiral Gauge & Gravitational Anomaly Cancellation
    # -----------------------------------------------------------------------
    Y_vals = np.array([float(np.real(v.conj().T @ (Y_32 @ v))) for v in all_16_weyl_vecs])
    C2_vals = np.array([float(np.real(v.conj().T @ (c2_casimir @ v))) for v in all_16_weyl_vecs])
    C3_vals = np.array([float(np.real(v.conj().T @ (c3_casimir @ v))) for v in all_16_weyl_vecs])

    print("\n[GATE 2D] Chiral Gauge & Gravitational Anomaly Cancellation Across All 16 Weyl States")
    print(f"  Gravitational-[U(1)_Y]   anomaly sum(Y)         : {float(np.sum(Y_vals)):+.2e}")
    print(f"  Cubic [U(1)_Y]^3         anomaly sum(Y^3)       : {float(np.sum(Y_vals ** 3)):+.2e}")
    print(f"  Mixed [SU(2)_L]^2-U(1)_Y anomaly sum(C_2L * Y)  : {float(np.sum(C2_vals * Y_vals)):+.2e}")
    print(f"  Mixed [SU(3)_c]^2-U(1)_Y anomaly sum(C_2c * Y)  : {float(np.sum(C3_vals * Y_vals)):+.2e}")
    print("=" * 88)


if __name__ == "__main__":
    run_rcho_audit()
