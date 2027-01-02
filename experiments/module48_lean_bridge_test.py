"""Python bridge test for ProjectBarbarosa.Module48 (Two-body decay & Källén function).

Verifies all 10 Lean 4 theorems over 500 deterministic randomized trials.
"""

import random


def add_mom(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mass_sq(k):
    return k[0] * k[0] - k[1] * k[1]


def dot_mom(a, b):
    return a[0] * b[0] - a[1] * b[1]


def kallen(x, y, z):
    return x * x + y * y + z * z - 2 * x * y - 2 * x * z - 2 * y * z


def main():
    rng = random.Random(20270102 + 48)
    trials = 500

    for _ in range(trials):
        x = rng.randint(-40, 40)
        y = rng.randint(-40, 40)
        z = rng.randint(-40, 40)
        m1 = rng.randint(-25, 25)
        m2 = rng.randint(-25, 25)
        k1 = (rng.randint(-40, 40), rng.randint(-40, 40))
        k2 = (rng.randint(-40, 40), rng.randint(-40, 40))
        P = add_mom(k1, k2)

        # 1. kallen_symm_12
        assert kallen(x, y, z) == kallen(y, x, z)

        # 2. kallen_symm_23
        assert kallen(x, y, z) == kallen(x, z, y)

        # 3. kallen_cyclic
        assert kallen(x, y, z) == kallen(y, z, x)

        # 4. kallen_diff_sq_form
        assert kallen(x, y, z) == (x - y - z) ** 2 - 4 * y * z

        # 5. kallen_threshold_zero_sum
        assert kallen((m1 + m2) ** 2, m1 * m1, m2 * m2) == 0

        # 6. kallen_threshold_zero_diff
        assert kallen((m1 - m2) ** 2, m1 * m1, m2 * m2) == 0

        # 7. kallen_equal_mass
        assert kallen(x, y, y) == x * (x - 4 * y)

        # 8. decay_dot_identity
        assert 2 * dot_mom(k1, k2) == mass_sq(P) - mass_sq(k1) - mass_sq(k2)

        # 9. decay_kallen_eq_4_gram
        assert kallen(mass_sq(P), mass_sq(k1), mass_sq(k2)) == 4 * (
            dot_mom(k1, k2) ** 2 - mass_sq(k1) * mass_sq(k2)
        )

        # 10. kallen_eq_4s_cm_p2
        cm_k1 = (rng.randint(-30, 30), rng.randint(-30, 30))
        cm_k2 = (rng.randint(-30, 30), -cm_k1[1])
        cm_P = add_mom(cm_k1, cm_k2)
        assert kallen(mass_sq(cm_P), mass_sq(cm_k1), mass_sq(cm_k2)) == (
            4 * mass_sq(cm_P) * (cm_k1[1] ** 2)
        )

    print(f"PASS: Module 48 bridge test ({trials}/{trials} trials verified)")


if __name__ == "__main__":
    main()
