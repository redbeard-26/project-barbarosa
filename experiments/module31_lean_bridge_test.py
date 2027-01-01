#!/usr/bin/env python3
"""
Project Barbarosa — Module 31 Python Bridge Test
Companion numerical & exact-integer verification for:
  Module31_NoCloningPurityAndEntropyCore.lean
Questions: Q11 (Information Conservation, Purity & No-Cloning) & Q10 (Arrow of Time)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import math
import random


def purity_num(x, y, z, r):
    return r * r + x * x + y * y + z * z


def purity_den(r):
    return 2 * r * r


def test_module31_core(n_trials: int = 500) -> dict:
    rng = random.Random(3101)
    for _ in range(n_trials):
        r = rng.randint(1, 200)
        x = rng.randint(-r, r)
        y = rng.randint(-r, r)
        z = rng.randint(-r, r)
        pnum = purity_num(x, y, z, r)
        pden = purity_den(r)
        assert pnum >= r * r
        assert (pnum == r * r) == (x == 0 and y == 0 and z == 0)
        if x * x + y * y + z * z <= r * r:
            assert pnum <= pden
            assert (pnum == pden) == (x * x + y * y + z * z == r * r)

        # No-cloning inner product equation p*q = p*p => p = 0 or p = q
        q = rng.randint(1, 200)
        for p in (0, q):
            assert p * q == p * p
        p_mid = rng.randint(1, q - 1) if q > 1 else 0
        if 0 < p_mid < q:
            assert p_mid * q != p_mid * p_mid

    # Exact binomial witnesses
    assert [math.comb(2, k) for k in range(3)] == [1, 2, 1]
    assert [math.comb(4, k) for k in range(5)] == [1, 4, 6, 4, 1]
    assert [math.comb(6, k) for k in range(7)] == [1, 6, 15, 20, 15, 6, 1]
    assert sum(math.comb(2, k) for k in range(3)) == 4
    assert sum(math.comb(4, k) for k in range(5)) == 16
    assert sum(math.comb(6, k) for k in range(7)) == 64

    return {
        "status": "PASS",
        "trials": n_trials,
        "peak_n6_ratio": math.comb(6, 3) / 64.0,
    }


def main():
    r = test_module31_core(500)
    print(f"Module 31 Purity, No-Cloning & Microstate Core ({r['trials']} trials): {r['status']}")
    print(f"  N=6 equilibrium macrostate fraction C(6,3)/2^6 = {r['peak_n6_ratio']:.4f} (20/64)")
    print("ALL MODULE 31 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
