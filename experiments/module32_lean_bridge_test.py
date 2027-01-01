#!/usr/bin/env python3
"""
Project Barbarosa — Module 32 Python Bridge Test
Companion numerical & exact-integer verification for:
  Module32_FriedmannDecelerationAndEOSCore.lean
Question: Q05 (Dark Energy & Accelerating Cosmic Expansion)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import random


def accel_sign(num: int, den: int) -> int:
    return -(den + 3 * num)


def test_module32_core(n_trials: int = 500) -> dict:
    rng = random.Random(3201)
    for _ in range(n_trials):
        den = rng.randint(1, 500)
        num = rng.randint(-1500, 1500)
        assert (0 < accel_sign(num, den)) == (3 * num < -den)

        s = rng.randint(100, 5000)
        om_l = rng.randint(0, s)
        om_m = s - om_l
        assert (om_m - 2 * om_l < 0) == (s < 3 * om_l)

    assert accel_sign(-1, 1) == 2
    assert accel_sign(-1, 3) == 0
    assert accel_sign(0, 1) == -1
    assert accel_sign(1, 3) == 2 * accel_sign(0, 3)

    # Planck-2018 flat LCDM exact values
    om_m, om_l = 0.315, 0.685
    q0 = om_m / 2.0 - om_l
    z_acc = (2.0 * om_l / om_m) ** (1.0 / 3.0) - 1.0
    assert 0.6 < z_acc < 0.7

    return {
        "status": "PASS",
        "trials": n_trials,
        "q0_planck2018": q0,
        "z_acc_planck2018": z_acc,
    }


def main():
    r = test_module32_core(500)
    print(f"Module 32 Friedmann Acceleration & EOS Core ({r['trials']} trials): {r['status']}")
    print(f"  Planck-2018 flat LCDM: q0 = {r['q0_planck2018']:.4f}, z_acc = {r['z_acc_planck2018']:.4f}")
    print("ALL MODULE 32 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
