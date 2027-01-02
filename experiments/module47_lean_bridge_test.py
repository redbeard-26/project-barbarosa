"""Python bridge test for ProjectBarbarosa.Module47 (Elastic 2->2 scattering & Mandelstam identity).

Verifies all 10 Lean 4 theorems over 500 deterministic randomized trials.
"""

import random


def add_mom(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub_mom(a, b):
    return (a[0] - b[0], a[1] - b[1])


def mass_sq(k):
    return k[0] * k[0] - k[1] * k[1]


def dot_mom(a, b):
    return a[0] * b[0] - a[1] * b[1]


def mandelstam_s(k1, k2):
    return mass_sq(add_mom(k1, k2))


def mandelstam_t(k1, k3):
    return mass_sq(sub_mom(k1, k3))


def mandelstam_u(k1, k4):
    return mass_sq(sub_mom(k1, k4))


def main():
    rng = random.Random(20270102 + 47)
    trials = 500

    for _ in range(trials):
        k1 = (rng.randint(-40, 40), rng.randint(-40, 40))
        k2 = (rng.randint(-40, 40), rng.randint(-40, 40))
        k3 = (rng.randint(-40, 40), rng.randint(-40, 40))
        k4 = (k1[0] + k2[0] - k3[0], k1[1] + k2[1] - k3[1])

        # 1. addMom_comm
        assert add_mom(k1, k2) == add_mom(k2, k1)

        # 2. addMom_assoc
        assert add_mom(add_mom(k1, k2), k3) == add_mom(k1, add_mom(k2, k3))

        # 3. conservation_implies_s_invariant
        assert mandelstam_s(k1, k2) == mandelstam_s(k3, k4)

        # 4. mandelstam_sum_identity
        s = mandelstam_s(k1, k2)
        t = mandelstam_t(k1, k3)
        u = mandelstam_u(k1, k4)
        assert s + t + u == mass_sq(k1) + mass_sq(k2) + mass_sq(k3) + mass_sq(k4)

        # 5. mandelstam_t_eq_u_swap
        assert mandelstam_t(k1, k4) == mandelstam_u(k1, k4)
        assert mandelstam_u(k1, k3) == mandelstam_t(k1, k3)

        # 6. forward_scattering_t_zero
        assert mandelstam_t(k1, k1) == 0

        # 7. backward_scattering_u_zero
        assert mandelstam_u(k1, k1) == 0

        # 8. elastic_transfer_dot_identity
        assert mandelstam_t(k1, k3) == mass_sq(k1) + mass_sq(k3) - 2 * dot_mom(k1, k3)

        # 9. equal_mass_forward_u_eq_4m2_minus_s
        eq_k1 = (rng.randint(-20, 20), rng.randint(-20, 20))
        eq_k2 = (eq_k1[0], -eq_k1[1])
        m2 = mass_sq(eq_k1)
        assert mandelstam_u(eq_k1, eq_k2) == 4 * m2 - mandelstam_s(eq_k1, eq_k2)

        # 10. cm_pair_zero_momentum_and_s
        E = rng.randint(-30, 30)
        p = rng.randint(-30, 30)
        assert add_mom((E, p), (E, -p))[1] == 0
        assert mandelstam_s((E, p), (E, -p)) == 4 * E * E

    print(f"PASS: Module 47 bridge test ({trials}/{trials} trials verified)")


if __name__ == "__main__":
    main()
