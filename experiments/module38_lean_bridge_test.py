#!/usr/bin/env python3
"""
Project Barbarosa — Module 38 Python Bridge Test
Exact integer verification for:
  Module38_CHSHBellAndTsirelsonCore.lean
Questions: Q11/Q13 (Quantum Nonlocality & Correlations), Q10 (Information Bounds)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import itertools
import random


def chsh(a0, a1, b0, b1):
    return a0 * b0 + a0 * b1 + a1 * b0 - a1 * b1


def main():
    # 1. Exhaustive LHV check (all 16 spin assignments)
    for a0, a1, b0, b1 in itertools.product((-1, 1), repeat=4):
        s = chsh(a0, a1, b0, b1)
        assert -2 <= s <= 2
        assert s * s == 4

    # 2. Tsirelson scaled witness (e = 707/1000 < 1/sqrt(2))
    assert 2 * 707 * 707 < 1000 * 1000
    s_q = 707 + 707 + 707 - (-707)
    assert s_q == 2828
    assert 4 * 1000 * 1000 < s_q * s_q < 8 * 1000 * 1000

    # 3. PR-box super-quantum separation
    s_pr = 1 + 1 + 1 - (-1)
    assert s_pr == 4 and s_pr * s_pr == 16 and 8 < s_pr * s_pr

    # 4. Algebraic factorization over 500 random integer quadruples
    rng = random.Random(3801)
    for _ in range(500):
        a0, a1, b0, b1 = [rng.randint(-1000, 1000) for _ in range(4)]
        assert chsh(a0, a1, b0, b1) == a0 * (b0 + b1) + a1 * (b0 - b1)

    print("Module 38 Bell-CHSH / Tsirelson / PR-Box Core (16 LHV + witness + 500 factorization): PASS")
    print("ALL MODULE 38 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
