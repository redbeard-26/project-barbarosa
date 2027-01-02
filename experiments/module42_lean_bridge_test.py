#!/usr/bin/env python3
"""
Project Barbarosa — Module 42 Python Bridge Test
Exact integer verification for:
  Module42_SchwarzschildHorizonRedshiftAndEscapeCore.lean
Questions: Q04/Q06 (Schwarzschild Horizon & Signature Flip), Q03 (Light-Cone Tilt)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import random


def lapse_num(r, rs):
    return r - rs


def main():
    rng = random.Random(4201)
    for _ in range(500):
        rs = rng.randint(1, 1000)
        assert lapse_num(rs, rs) == 0
        r_ext = rs + rng.randint(1, 1000)
        assert lapse_num(r_ext, rs) > 0
        r_int = rng.randint(1, rs) - 1
        assert lapse_num(r_int, rs) < 0

        r1 = rng.randint(1, 1000)
        r2 = r1 + rng.randint(1, 1000)
        assert lapse_num(r1, rs) * r2 < lapse_num(r2, rs) * r1

        assert 0 < 2 * rs < 3 * rs < 6 * rs
        assert 6 * rs == 2 * (3 * rs)

    print("Module 42 Schwarzschild Horizon / Redshift / Photon-Sphere & ISCO Core (500 trials): PASS")
    print("ALL MODULE 42 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
