"""
Project Barbarosa — Q18 Companion Bridge Test (2027-01-01)
Maps directly to pure Lean 4 core proposal:
  formal/proposals/2027-01-01/Q18_ChargeQuantizationGap.lean

Targets:
  - Q18 (Charge quantization in 1/3 and 1 multiples & SM gauge group
    (SU(3)_c x SU(2)_L x U(1)_Y) / Z_6)
  - Extends Module 20B (hard-coded SM verification) and Module 25B (sin^2 theta_W = 3/8)
    by closing the uniqueness & quotient gaps:
      1. Exact anomaly-cancellation reduction for (q, u, d, l, e, n) in 6*Y units.
      2. Uniqueness of SM hypercharge (1, -4, 2, -3, 6, 0) up to overall scale q
         and u^c <-> d^c relabeling when n = 0 (Majorana nu_R^c) and q != 0.
      3. Exhaustive characterization of the exact Z_6 center kernel inside
         Z_3 x Z_2 x Z_6 (36 elements -> exactly 6 trivial elements).
      4. Direct derivation of 1/3 and 1 electric charge congruences from Z_6 triviality.
      5. Honest negative results:
           (a) q = 0 leaves a 1-parameter non-SM anomaly-free branch (d = -u, n = -e).
           (b) Allowing Dirac nu_R^c hypercharge n = delta != 0 leaves an exact
               1-parameter B-L flat direction (1, -4+delta, 2-delta, -3, 6-delta, delta)
               that satisfies ALL FOUR gauge/gravitational anomalies.
           (c) Only delta % 6 == 0 preserves the Z_6 quotient (delta = 0 is SM;
               delta = 6 is u^c <-> d^c & e^c <-> nu^c relabeling; delta = 1..5 break Z_6).
"""

import random

# (name, colorDim, trialityPhase6, weakDim, weakPhase6, t3L2, y6)
# trialityPhase6: 3 -> 2, 3bar -> 4, 1 -> 0
# weakPhase6:     2 -> 3, 1 -> 0
SM_GEN = [
    ("nu_L",   1, 0, 2, 3,  1, -3),
    ("e_L",    1, 0, 2, 3, -1, -3),
    ("u_R^c",  3, 4, 1, 0,  0, -4),
    ("d_R^c",  3, 4, 1, 0,  0,  2),
    ("u_L",    3, 2, 2, 3,  1,  1),
    ("d_L",    3, 2, 2, 3, -1,  1),
    ("nu_R^c", 1, 0, 1, 0,  0,  0),
    ("e_R^c",  1, 0, 1, 0,  0,  6),
]


def anomalies(q: int, u: int, d: int, l: int, e: int, n: int) -> tuple[int, int, int, int]:
    """Return (SU3^2 U1, SU2^2 U1, grav^2 U1, U1^3) anomalies for one generation."""
    a_su3 = 2 * q + u + d
    a_su2 = 3 * q + l
    a_grav = 6 * q + 3 * u + 3 * d + 2 * l + e + n
    a_u1_3 = 6 * q**3 + 3 * u**3 + 3 * d**3 + 2 * l**3 + e**3 + n**3
    return (a_su3, a_su2, a_grav, a_u1_3)


def reduced_cubic_lhs(q: int, u: int, d: int, e: int, n: int) -> int:
    """Factored U(1)^3 anomaly after substituting linear equations: q * (8*q^2 + u*d - e*n)."""
    return q * (8 * q * q + u * d - e * n)


def center_phase_6(tri_p: int, weak_p: int, y6: int, a: int, b: int, c: int) -> int:
    """Center phase mod 6 for (a, b, c) in Z_3 x Z_2 x Z_6."""
    return (tri_p * a + weak_p * b + y6 * c) % 6


def main() -> None:
    rng = random.Random(2027010118)
    n_trials = 500

    # 1. Exact anomaly identity check across 500 randomized linear-solved tuples
    identity_ok = 0
    for _ in range(n_trials):
        q = rng.randint(-12, 12)
        u = rng.randint(-12, 12)
        n = rng.randint(-12, 12)
        d = -2 * q - u
        l = -3 * q
        e = 6 * q - n
        _, _, _, a_u1_3 = anomalies(q, u, d, l, e, n)
        if a_u1_3 == 18 * reduced_cubic_lhs(q, u, d, e, n):
            identity_ok += 1

    # 2. Exhaustive uniqueness check for n = 0, q != 0 over q in [-6, 6]\{0}
    uniqueness_ok = True
    found_solutions = []
    for q in range(-6, 7):
        if q == 0:
            continue
        for u in range(-30, 31):
            d = -2 * q - u
            l = -3 * q
            e = 6 * q
            if anomalies(q, u, d, l, e, 0) == (0, 0, 0, 0):
                found_solutions.append((q, u, d, l, e, 0))
                if (u, d) not in {(-4 * q, 2 * q), (2 * q, -4 * q)}:
                    uniqueness_ok = False

    # 3. Exhaustive Z_6 center kernel check inside Z_3 x Z_2 x Z_6 (36 elements)
    trivial_elements = []
    for a in range(3):
        for b in range(2):
            for c in range(6):
                if all(center_phase_6(tp, wp, y, a, b, c) == 0 for _, _, tp, _, wp, _, y in SM_GEN):
                    trivial_elements.append((a, b, c))
    expected_z6 = [(k % 3, k % 2, k % 6) for k in range(6)]
    z6_exact_ok = (len(trivial_elements) == 6 and sorted(trivial_elements) == sorted(expected_z6))

    # 4. Charge integrality / triality congruence check from Z_6 triviality
    congruence_ok = True
    for name, cdim, tp, wdim, wp, t3l2, y in SM_GEN:
        q6 = 3 * t3l2 + y
        if cdim == 1 and q6 % 6 != 0:
            congruence_ok = False
        if tp == 2 and q6 % 6 not in (4, 1):
            # Actually 6*Q = 3*(2*T_3L) + y6; for u_L (t3l2=1, y=1): q6=4; d_L (t3l2=-1, y=1): q6=-2 === 4 (mod 6)
            congruence_ok = False
        if tp == 2 and q6 % 6 != 4:
            congruence_ok = False
        if tp == 4 and q6 % 6 != 2:
            congruence_ok = False

    # 5. Honest negative results:
    # (a) q = 0 anomaly-free non-SM family: (0, u, -u, 0, -n, n)
    q0_family_ok = all(anomalies(0, u, -u, 0, -n, n) == (0, 0, 0, 0) for u in range(-5, 6) for n in range(-5, 6))

    # (b) B-L flat direction when n = delta != 0 is allowed: (1, -4+delta, 2-delta, -3, 6-delta, delta)
    bl_deltas = list(range(-6, 13))
    bl_anomaly_free_all = all(
        anomalies(1, -4 + d, 2 - d, -3, 6 - d, d) == (0, 0, 0, 0)
        for d in bl_deltas
    )
    bl_z6_preserving = [
        d for d in bl_deltas
        if all(
            center_phase_6(tp, wp, y_shifted, 1, 1, 1) == 0
            for (tp, wp, y_shifted) in [
                (0, 3, -3),
                (4, 0, -4 + d),
                (4, 0,  2 - d),
                (2, 3,  1),
                (0, 0,  d),
                (0, 0,  6 - d),
            ]
        )
    ]
    # Note: u_R^c, d_R^c, e_R^c, nu_R^c shifted by delta preserve Z_6 iff delta % 6 == 0
    bl_z6_matches_mod6 = all((d in bl_z6_preserving) == (d % 6 == 0) for d in bl_deltas)
    delta1_breaks_z6 = (center_phase_6(4, 0, -4 + 1, 1, 1, 1) != 0)

    print("=== Q18 Lean 4 Bridge Test (2027-01-01) ===")
    print(f"Trials: {n_trials}")
    print(f"anomaly_reduction_identity_ok: {identity_ok}/{n_trials}")
    print(f"sm_uniqueness_n0_qne0 (|q|<=6, |u|<=30): {uniqueness_ok} ({len(found_solutions)} solutions, strictly SM + u<->d)")
    print(f"z6_center_kernel_exact (36 -> 6): {z6_exact_ok}")
    print(f"z6_trivial_elements: {sorted(trivial_elements)}")
    print(f"charge_congruence_from_z6_ok: {congruence_ok}")
    print(f"NEGATIVE_RESULT_1 (q=0 non-SM branch satisfies all 4 anomalies): {q0_family_ok}")
    print(f"NEGATIVE_RESULT_2 (n=delta B-L branch satisfies all 4 anomalies for all delta in [-6,12]): {bl_anomaly_free_all}")
    print(f"z6_breaks_non_mod6_deltas: {bl_z6_matches_mod6} (preserving deltas in [-6,12]: {bl_z6_preserving})")
    print(f"delta=1_uRc_center_phase_mod6: {center_phase_6(4, 0, -3, 1, 1, 1)} (breaks Z_6: {delta1_breaks_z6})")

    all_pass = (
        identity_ok == n_trials
        and uniqueness_ok
        and len(found_solutions) == 24
        and z6_exact_ok
        and congruence_ok
        and q0_family_ok
        and bl_anomaly_free_all
        and bl_z6_matches_mod6
        and delta1_breaks_z6
    )
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
