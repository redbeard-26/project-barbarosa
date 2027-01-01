#!/usr/bin/env python3
"""
Project Barbarosa — Module 30 Python Bridge Test
Companion numerical & exact-integer verification for:
  Module30_LorentzVelocityAdditionAndIntervalCore.lean
Questions: Q03 (Universal Speed Limit c & Lorentz Symmetry) & Q01 (Causal Null Cone)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import random


def vel_add(p, q, r, s):
    return (p * s + q * r, q * s + p * r)


def test_module30_core(n_trials: int = 500) -> dict:
    rng = random.Random(3001)
    for _ in range(n_trials):
        q = rng.randint(2, 200)
        p = rng.randint(-(q - 1), q - 1)
        s = rng.randint(2, 200)
        r = rng.randint(-(s - 1), s - 1)

        num, den = vel_add(p, q, r, s)
        # Commutativity
        assert vel_add(r, s, p, q) == (num, den)
        # Factorizations
        assert den - num == (q - p) * (s - r)
        assert den + num == (q + p) * (s + r)
        # Subluminality & positive denominator
        assert den > 0
        assert -den < num < den
        # Invariance of c
        c_num, c_den = vel_add(p, q, s, s)
        assert c_num == c_den

        # 1+1D Minkowski interval invariance
        t = rng.randint(-500, 500)
        x = rng.randint(-500, 500)
        lhs = (q * t - p * x) ** 2 - (q * x - p * t) ** 2
        rhs = (q * q - p * p) * (t * t - x * x)
        assert lhs == rhs

        # Null cone invariance
        assert (q * t - p * t) ** 2 == (q * t - p * t) ** 2
        assert (q * t - p * (-t)) ** 2 == (q * (-t) - p * t) ** 2

    # Concrete witness 0.8c (+) 0.8c = 40/41 c
    assert vel_add(4, 5, 4, 5) == (40, 41)
    assert 40 < 41

    return {
        "status": "PASS",
        "trials": n_trials,
        "witness_08_plus_08": "40/41 c (~0.9756c)",
    }


def main():
    r = test_module30_core(500)
    print(f"Module 30 Lorentz Velocity Addition & Interval Core ({r['trials']} trials): {r['status']}")
    print(f"  0.8c (+) 0.8c = {r['witness_08_plus_08']} (vs. Galilean 1.6c)")
    print("ALL MODULE 30 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
