#!/usr/bin/env python3
"""
Project Barbarosa — Module 34 Python Bridge Test
Companion numerical & exhaustive truth-table verification for:
  Module34_LandauerErasureAndReversibleLogicCore.lean
Questions: Q10 (Irreversibility / Arrow of Time), Q11 (Information Conservation),
           Q07 (Finite-Bandwidth Erasure Cost)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import itertools
import math


def not_gate(b):
    return not b


def cnot_gate(p):
    c, t = p
    return (c, (not t) if c else t)


def toffoli_gate(s):
    a, b, c = s
    return (a, b, (not c) if (a and b) else c)


def test_module34_core() -> dict:
    # Exhaustive involution checks
    for b in (False, True):
        assert not_gate(not_gate(b)) == b
    for p in itertools.product((False, True), repeat=2):
        assert cnot_gate(cnot_gate(p)) == p
    for s in itertools.product((False, True), repeat=3):
        assert toffoli_gate(toffoli_gate(s)) == s

    # Non-injective collisions
    assert (False and False) == (False and True) == (True and False) == False
    assert (True and True) is True

    # Landauer bit-erasure cost in units of k_B * T * ln(2)
    # 1 bit erased at 300 K: k_B * 300 * ln(2) ~= 2.87e-21 J
    k_B = 1.380649e-23
    e_landauer_300k = k_B * 300.0 * math.log(2.0)
    assert 2.8e-21 < e_landauer_300k < 2.9e-21

    for n in range(1, 30):
        assert (2 ** n) > 0
        assert (2 ** n) < (2 ** (n + 1))

    return {
        "status": "PASS",
        "toffoli_states_checked": 8,
        "landauer_300k_joules": e_landauer_300k,
    }


def main():
    r = test_module34_core()
    print(f"Module 34 Reversible Logic & Landauer Core: {r['status']}")
    print(f"  Toffoli exhaustive check: {r['toffoli_states_checked']}/8 involutions PASS")
    print(f"  1-bit Landauer floor at 300 K = {r['landauer_300k_joules']:.3e} J")
    print("ALL MODULE 34 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
