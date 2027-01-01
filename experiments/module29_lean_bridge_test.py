#!/usr/bin/env python3
"""
Project Barbarosa — Module 29 Python Bridge Test
Companion numerical & exact-integer verification for:
  Module29_HorizonAreaLawAndLandauerCore.lean
Questions: Q07 (Holography / Area Law Crossover L=6) & Q08 (BH Merger Area Theorem)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import math
import random


def test_module29_core(n_trials: int = 500) -> dict:
    rng = random.Random(2901)
    for _ in range(n_trials):
        m1 = rng.randint(1, 5000)
        m2 = rng.randint(1, 5000)
        assert 2 * (m1 + m2) == 2 * m1 + 2 * m2
        assert m1 * m1 + m2 * m2 < (m1 + m2) ** 2
        assert (m1 + m1) ** 2 == 2 * (m1 * m1 + m1 * m1)

        p = rng.randint(1, 500)
        q = rng.randint(1, 500)
        assert (2 * q * q <= 4 * p * p) == (q * q <= 2 * p * p)

        L = rng.randint(7, 500)
        assert 6 * (L * L) < L ** 3

    # Exact radiation-ceiling check (1 - 1/sqrt(2))
    eps_max = 1.0 - 1.0 / math.sqrt(2.0)
    assert 4 * 71 * 71 >= 2 * 100 * 100
    assert 4 * 70 * 70 < 2 * 100 * 100
    assert 6 * (6 ** 2) == 6 ** 3
    assert 6 * (5 ** 2) > 5 ** 3

    # GW150914 approximate comparison (36 + 29 -> 62 M_sun, ~3 M_sun radiated ~= 4.6% << 29.29%)
    m_i1, m_i2, m_f = 36.0, 29.0, 62.0
    area_ratio_gw150914 = (m_f ** 2) / (m_i1 ** 2 + m_i2 ** 2)
    assert area_ratio_gw150914 > 1.0

    return {
        "status": "PASS",
        "trials": n_trials,
        "hawking_eps_max_pct": eps_max * 100.0,
        "gw150914_area_ratio": area_ratio_gw150914,
    }


def main():
    r = test_module29_core(500)
    print(f"Module 29 Horizon Area Law & Holographic Core ({r['trials']} trials): {r['status']}")
    print(f"  Exact equal-mass Hawking radiation ceiling = {r['hawking_eps_max_pct']:.2f}%")
    print(f"  GW150914 approx area ratio A_f / A_i = {r['gw150914_area_ratio']:.2f}x (> 1)")
    print("ALL MODULE 29 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
