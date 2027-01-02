"""Python bridge test for ProjectBarbarosa.Module46 (1+1D energy-momentum dispersion & NEC positivity).

Verifies all 10 Lean 4 theorems over 500 deterministic randomized trials.
"""

import random


def mass_sq(k):
    return k[0] * k[0] - k[1] * k[1]


def dot_mom(k1, k2):
    return k1[0] * k2[0] - k1[1] * k2[1]


def add_mom(k1, k2):
    return (k1[0] + k2[0], k1[1] + k2[1])


def is_massless(k):
    return mass_sq(k) == 0


def is_future_causal(k):
    return k[0] >= k[1] and k[0] >= -k[1]


def main():
    rng = random.Random(20270102 + 46)
    trials = 500

    for i in range(trials):
        k1 = (rng.randint(-40, 40), rng.randint(-40, 40))
        k2 = (rng.randint(-40, 40), rng.randint(-40, 40))
        w1 = rng.randint(-30, 30)
        w2 = rng.randint(-30, 30)
        m = rng.randint(-30, 30)
        a = rng.randint(1, 15)
        b = rng.randint(1, 15)

        # 1. massSq_eq_null_prod
        assert mass_sq(k1) == (k1[0] + k1[1]) * (k1[0] - k1[1])

        # 2. massless_iff_abs_eq
        assert is_massless(k1) == (k1[0] == k1[1] or k1[0] == -k1[1])

        # 3. dotMom_symm
        assert dot_mom(k1, k2) == dot_mom(k2, k1)

        # 4. energy_momentum_add_massSq
        assert mass_sq(add_mom(k1, k2)) == mass_sq(k1) + mass_sq(k2) + 2 * dot_mom(k1, k2)

        # 5. two_photon_invariant_mass_eq
        ph1 = (w1, w1 if i % 2 == 0 else -w1)
        ph2 = (w2, w2 if i % 3 == 0 else -w2)
        assert mass_sq(add_mom(ph1, ph2)) == 2 * dot_mom(ph1, ph2)

        # 6. two_photon_collinear_massless
        assert mass_sq(add_mom((w1, w1), (w2, w2))) == 0

        # 7. two_photon_headon_mass_sq
        assert mass_sq(add_mom((w1, w1), (w2, -w2))) == 4 * w1 * w2

        # 8. future_causal_dot_nonneg
        if is_future_causal(k1) and is_future_causal(k2):
            assert dot_mom(k1, k2) >= 0

        # 9. rest_frame_energy_sq_eq_massSq
        assert mass_sq((m, 0)) == m * m

        # 10. bondi_null_dispersion_preserved
        pp = k1[0] + k1[1]
        pm = k1[0] - k1[1]
        assert ((a * a * pp) * (b * b * pm) == 0) == (pp * pm == 0)

    print(f"PASS: Module 46 bridge test ({trials}/{trials} trials verified)")


if __name__ == "__main__":
    main()
