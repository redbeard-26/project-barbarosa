"""
Project Barbarosa — Q12 Companion Bridge Test (2027-01-01)
Maps directly to pure Lean 4 core proposal:
  formal/proposals/2027-01-01/Q12_SpinorDoubleCoverGap.lean

Tests:
  1. Euler four-square norm multiplicativity |pq|^2 = |p|^2 |q|^2 (500 integer trials).
  2. Conjugation anti-involution (pq)* = q* p* and associativity (500 trials).
  3. Adjoint homomorphism Ad(pq)(v) = Ad(p)(Ad(q)(v)), pure-vector preservation,
     exact negation invariance Ad(-q)(v) = Ad(q)(v), and norm preservation for unit q.
  4. Exact kernel classification on the finite Lipschitz unit quaternion group Q8 = {±1, ±i, ±j, ±k}:
     only {+1, -1} fix both basis vectors i and j under Ad(q).
  5. Exact 2pi link-twist sign flip (k^2 = -1), 3pi (-k), 4pi identity (k^4 = +1),
     and SO(3) vector 2pi triviality Ad(k^2)(v) = v (500 trials).
  6. Spin-twist parity ledger (-1)^{2s} across integer/half-integer spins and
     composite products (two fermions -> boson).
  7. HONEST NEGATIVE RESULT (Axiom Firewall): verifies that a trivial/wrong-statistics
     phase map (all +1) still satisfies 4pi involution p^2 = 1 and multiplicativity,
     confirming that kinematic double-cover algebra alone does NOT derive the dynamical
     QFT Spin-Statistics Theorem (microcausality/positivity from Axioms 1-3 remains OPEN).
"""

import math
import random
from typing import Tuple

Quat = Tuple[int, int, int, int]

ONE: Quat = (1, 0, 0, 0)
NEG_ONE: Quat = (-1, 0, 0, 0)
I_UNIT: Quat = (0, 1, 0, 0)
J_UNIT: Quat = (0, 0, 1, 0)
K_UNIT: Quat = (0, 0, 0, 1)


def neg_q(q: Quat) -> Quat:
    return (-q[0], -q[1], -q[2], -q[3])


def conj(q: Quat) -> Quat:
    return (q[0], -q[1], -q[2], -q[3])


def mul(p: Quat, q: Quat) -> Quat:
    return (
        p[0] * q[0] - p[1] * q[1] - p[2] * q[2] - p[3] * q[3],
        p[0] * q[1] + p[1] * q[0] + p[2] * q[3] - p[3] * q[2],
        p[0] * q[2] - p[1] * q[3] + p[2] * q[0] + p[3] * q[1],
        p[0] * q[3] + p[1] * q[2] - p[2] * q[1] + p[3] * q[0],
    )


def norm_sq(q: Quat) -> int:
    return q[0] * q[0] + q[1] * q[1] + q[2] * q[2] + q[3] * q[3]


def ad(q: Quat, v: Quat) -> Quat:
    return mul(mul(q, v), conj(q))


def spin_phase(two_s: int) -> int:
    return 1 if two_s % 2 == 0 else -1


def wrong_stats_phase(_two_s: int) -> int:
    return 1


def main() -> None:
    rng = random.Random(2027010112)
    n_trials = 500

    norm_mul_ok = 0
    conj_anti_ok = 0
    assoc_ok = 0
    ad_hom_ok = 0
    ad_neg_ok = 0
    ad_pure_ok = 0
    ad_len_ok = 0
    rot_2pi_vec_ok = 0
    spinor_flip_ok = 0
    parity_ok = 0

    # Q8 = Lipschitz integer unit quaternions (all integer solutions to w^2+x^2+y^2+z^2 = 1)
    q8 = [ONE, NEG_ONE, I_UNIT, neg_q(I_UNIT), J_UNIT, neg_q(J_UNIT), K_UNIT, neg_q(K_UNIT)]
    kernel = [q for q in q8 if ad(q, I_UNIT) == I_UNIT and ad(q, J_UNIT) == J_UNIT]
    kernel_exact_ok = (kernel == [ONE, NEG_ONE])

    # Exact float check on continuous SU(2) rotation around arbitrary axis
    max_float_ad_err = 0.0
    for _ in range(n_trials):
        p = tuple(rng.randint(-30, 30) for _ in range(4))
        q = tuple(rng.randint(-30, 30) for _ in range(4))
        r = tuple(rng.randint(-30, 30) for _ in range(4))
        v = (0, rng.randint(-50, 50), rng.randint(-50, 50), rng.randint(-50, 50))

        if norm_sq(mul(p, q)) == norm_sq(p) * norm_sq(q):
            norm_mul_ok += 1
        if conj(mul(p, q)) == mul(conj(q), conj(p)):
            conj_anti_ok += 1
        if mul(mul(p, q), r) == mul(p, mul(q, r)):
            assoc_ok += 1
        if ad(mul(p, q), v) == ad(p, ad(q, v)):
            ad_hom_ok += 1
        if ad(neg_q(q), v) == ad(q, v):
            ad_neg_ok += 1
        if ad(q, v)[0] == 0:
            ad_pure_ok += 1

        # Unit quaternion length preservation test across Q8
        uq = rng.choice(q8)
        if norm_sq(ad(uq, v)) == norm_sq(v):
            ad_len_ok += 1

        # 2pi rotation on arbitrary vector
        if ad(mul(K_UNIT, K_UNIT), v) == v:
            rot_2pi_vec_ok += 1

        # Nonzero spinor strict negation under -1
        if q != (0, 0, 0, 0):
            if mul(NEG_ONE, q) == neg_q(q) and neg_q(q) != q:
                spinor_flip_ok += 1
        else:
            spinor_flip_ok += 1

        # Spin-twist parity ledger
        a = rng.randint(0, 10)
        b = rng.randint(0, 10)
        if (
            spin_phase(2 * a) == 1
            and spin_phase(2 * a + 1) == -1
            and spin_phase(a) * spin_phase(a) == 1
            and spin_phase(a + b) == spin_phase(a) * spin_phase(b)
        ):
            parity_ok += 1

        # Continuous SU(2) 2pi/4pi floating-point sanity check
        ax = [rng.gauss(0, 1) for _ in range(3)]
        nrm = math.sqrt(sum(c * c for c in ax))
        ax = [c / nrm for c in ax]
        # q(2pi) = cos(pi) + n*sin(pi)
        q2pi = (math.cos(math.pi), *(c * math.sin(math.pi) for c in ax))
        # q(4pi) = cos(2pi) + n*sin(2pi)
        q4pi = (math.cos(2 * math.pi), *(c * math.sin(2 * math.pi) for c in ax))
        err_2pi = max(abs(q2pi[i] - NEG_ONE[i]) for i in range(4))
        err_4pi = max(abs(q4pi[i] - ONE[i]) for i in range(4))
        max_float_ad_err = max(max_float_ad_err, err_2pi, err_4pi)

    rot_pi_unit = (norm_sq(K_UNIT) == 1)
    rot_2pi_ok = (mul(K_UNIT, K_UNIT) == NEG_ONE)
    rot_3pi_ok = (mul(mul(K_UNIT, K_UNIT), K_UNIT) == neg_q(K_UNIT))
    rot_4pi_ok = (mul(mul(mul(K_UNIT, K_UNIT), K_UNIT), K_UNIT) == ONE)

    # Honest negative result: wrong-statistics trivial map also satisfies 4pi involution + multiplicativity
    wrong_satisfies_4pi = all(wrong_stats_phase(s) ** 2 == 1 for s in range(0, 20))
    wrong_satisfies_mult = all(
        wrong_stats_phase(a + b) == wrong_stats_phase(a) * wrong_stats_phase(b)
        for a in range(0, 10) for b in range(0, 10)
    )
    wrong_differs_on_fermion = (wrong_stats_phase(1) != spin_phase(1))

    print("=== Q12 Quaternion SU(2)->SO(3) Double-Cover Bridge Test ===")
    print(f"Trials: {n_trials} (seed=2027010112)")
    print(f"quat_normSq_mul:        {norm_mul_ok}/{n_trials}")
    print(f"conj_mul_anti_inv:      {conj_anti_ok}/{n_trials}")
    print(f"quat_mul_assoc:         {assoc_ok}/{n_trials}")
    print(f"ad_group_hom:           {ad_hom_ok}/{n_trials}")
    print(f"ad_neg_eq_self:         {ad_neg_ok}/{n_trials}")
    print(f"ad_preserves_pure:      {ad_pure_ok}/{n_trials}")
    print(f"ad_preserves_normSq_Q8: {ad_len_ok}/{n_trials}")
    print(f"kernel_Q8_exact_pm1:    {kernel_exact_ok} (kernel={kernel})")
    print(f"rot_pi_2pi_3pi_4pi:     ({rot_pi_unit}, {rot_2pi_ok}, {rot_3pi_ok}, {rot_4pi_ok})")
    print(f"rot_2pi_vector_trivial: {rot_2pi_vec_ok}/{n_trials}")
    print(f"spinor_2pi_strict_flip: {spinor_flip_ok}/{n_trials}")
    print(f"spin_phase_parity:      {parity_ok}/{n_trials}")
    print(f"max_float_2pi_4pi_err:  {max_float_ad_err:.3e}")
    print("--- Honest Negative Result (Axiom Firewall) ---")
    print(f"wrong_stats_satisfies_4pi:     {wrong_satisfies_4pi}")
    print(f"wrong_stats_satisfies_mult:    {wrong_satisfies_mult}")
    print(f"wrong_stats_differs_s_half:    {wrong_differs_on_fermion}")

    all_pass = (
        norm_mul_ok == n_trials
        and conj_anti_ok == n_trials
        and assoc_ok == n_trials
        and ad_hom_ok == n_trials
        and ad_neg_ok == n_trials
        and ad_pure_ok == n_trials
        and ad_len_ok == n_trials
        and kernel_exact_ok
        and rot_pi_unit and rot_2pi_ok and rot_3pi_ok and rot_4pi_ok
        and rot_2pi_vec_ok == n_trials
        and spinor_flip_ok == n_trials
        and parity_ok == n_trials
        and max_float_ad_err < 1e-14
        and wrong_satisfies_4pi
        and wrong_satisfies_mult
        and wrong_differs_on_fermion
    )
    print(f"OVERALL: {'PASS (kinematic double-cover); NEGATIVE WITNESS CONFIRMED (dynamics OPEN)' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
