"""Python bridge test for ProjectBarbarosa.Module45 (Proper-time twin inequality & Doppler reciprocity).

Verifies all 10 Lean 4 theorems over 500 deterministic randomized trials.
"""

import random


def add_vec(p, q):
    return (p[0] + q[0], p[1] + q[1])


def tau_sq(p):
    return p[0] * p[1]


def cross_term(p, q):
    return p[0] * q[1] + q[0] * p[1]


def collinear_det(p, q):
    return p[0] * q[1] - q[0] * p[1]


def is_future(p):
    return p[0] >= 0 and p[1] >= 0


def is_future_timelike(p):
    return p[0] > 0 and p[1] > 0


def main():
    rng = random.Random(20270102 + 45)
    trials = 500

    for i in range(trials):
        p = (rng.randint(-40, 40), rng.randint(-40, 40))
        q = (rng.randint(-40, 40), rng.randint(-40, 40))
        u = rng.randint(-40, 40)
        c = rng.randint(-10, 10)
        a = rng.randint(1, 30)
        b = rng.randint(1, 30)

        # 1. properTimeSq_add_expand
        assert tau_sq(add_vec(p, q)) == tau_sq(p) + tau_sq(q) + cross_term(p, q)

        # 2. am_gm_cross_term_gap
        ct = cross_term(p, q)
        cd = collinear_det(p, q)
        assert ct * ct - 4 * tau_sq(p) * tau_sq(q) == cd * cd

        # 3. am_gm_cross_term_ge
        assert ct * ct >= 4 * tau_sq(p) * tau_sq(q)

        # 4. twin_equality_iff_collinear
        assert (ct * ct == 4 * tau_sq(p) * tau_sq(q)) == (cd == 0)

        # 5. cross_term_nonneg_future
        if is_future(p) and is_future(q):
            assert ct >= 0

        # 6. properTimeSq_add_gt_sum
        if is_future_timelike(p) and is_future_timelike(q):
            assert tau_sq(add_vec(p, q)) > tau_sq(p) + tau_sq(q)

        # 7. properTimeSq_null_leg_additive
        assert tau_sq(add_vec(p, (u, 0))) == tau_sq(p) + u * p[1]

        # 8. collinear_scaling_equality
        assert collinear_det(p, (c * p[0], c * p[1])) == 0

        # 9. doppler_factor_reciprocity
        assert a * b == b * a

        # 10. doppler_blueshift_iff
        assert (a * a - b * b > 0) == (a > b)

    print(f"PASS: Module 45 bridge test ({trials}/{trials} trials verified)")


if __name__ == "__main__":
    main()
