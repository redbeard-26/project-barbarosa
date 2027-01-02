#!/usr/bin/env python3
"""
Project Barbarosa — Module 40 Python Bridge Test
Exact integer verification for:
  Module40_CPTParityTimeReversalAndMinkowskiCore.lean
Questions: Q03 (Minkowski / O(1,3)), Q12/Q18 (Discrete Orientation), Q21 (CPT)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import random


def minkowski_sq(e):
    t, x, y, z, _ = e
    return t * t - x * x - y * y - z * z


def op_P(e):
    t, x, y, z, q = e
    return (t, -x, -y, -z, q)


def op_T(e):
    t, x, y, z, q = e
    return (-t, x, y, z, q)


def op_PT(e):
    t, x, y, z, q = e
    return (-t, -x, -y, -z, q)


def op_C(e):
    t, x, y, z, q = e
    return (t, x, y, z, -q)


def op_CPT(e):
    return op_C(op_P(op_T(e)))


def main():
    rng = random.Random(4001)
    for _ in range(500):
        e = tuple(rng.randint(-1000, 1000) for _ in range(5))
        s2 = minkowski_sq(e)
        assert op_P(op_P(e)) == e
        assert op_T(op_T(e)) == e
        assert op_PT(op_PT(e)) == e
        assert op_C(op_C(e)) == e
        assert op_P(op_T(e)) == op_T(op_P(e)) == op_PT(e)
        assert op_CPT(op_CPT(e)) == e
        for fn in (op_P, op_T, op_PT, op_C, op_CPT):
            assert minkowski_sq(fn(e)) == s2

    # O(1,3) four-component signatures (det, Lambda_00)
    comps = {
        "Id": (1 * 1 * 1 * 1, 1),
        "P": (1 * -1 * -1 * -1, 1),
        "T": (-1 * 1 * 1 * 1, -1),
        "PT": (-1 * -1 * -1 * -1, -1),
    }
    assert comps == {"Id": (1, 1), "P": (-1, 1), "T": (-1, -1), "PT": (1, -1)}

    print("Module 40 CPT / Parity / Time-Reversal / O(1,3) Core (500 trials + 4 components): PASS")
    print("ALL MODULE 40 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
