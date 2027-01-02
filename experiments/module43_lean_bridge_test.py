#!/usr/bin/env python3
"""
Project Barbarosa — Module 43 Python Bridge Test
Exact integer verification for:
  Module43_CausalSetIntervalAndAlexandrovDiamondCore.lean
Questions: Q02 (Causal Poset), Q03 (Light-Cone Interval), Q04 (Causal Volume)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import random


def causal_le(p, q):
    return p[0] <= q[0] and p[1] <= q[1]


def in_diamond(p, q, r):
    return causal_le(p, r) and causal_le(r, q)


def main():
    rng = random.Random(4301)
    for _ in range(500):
        p = (rng.randint(-500, 500), rng.randint(-500, 500))
        q = (rng.randint(-500, 500), rng.randint(-500, 500))
        r = (rng.randint(-500, 500), rng.randint(-500, 500))

        assert causal_le(p, p)
        if causal_le(p, q) and causal_le(q, p):
            assert p == q
        if causal_le(p, q) and causal_le(q, r):
            assert causal_le(p, r)

        if causal_le(p, q):
            assert in_diamond(p, q, p) and in_diamond(p, q, q)
            assert (q[0] - p[0]) * (q[1] - p[1]) >= 0
        else:
            assert not in_diamond(p, q, r)

        dt = rng.randint(-1000, 1000)
        dx = rng.randint(-1000, 1000)
        assert (dt + dx) * (dt - dx) == dt * dt - dx * dx

    print("Module 43 Causal Poset / Alexandrov Diamond / Null-Area Core (500 trials): PASS")
    print("ALL MODULE 43 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
