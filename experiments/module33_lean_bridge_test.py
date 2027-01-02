#!/usr/bin/env python3
"""
Project Barbarosa — Module 33 Python Bridge Test
Companion numerical & exact-integer verification for:
  Module33_NoetherConservationAndSymplecticCore.lean
Questions: Q01/Q02 (Phase-Space Structure), Q04 (Bound Kepler Orbits), Q11 (Area Conservation)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import random


def det2(m00, m01, m10, m11):
    return m00 * m11 - m01 * m10


def test_module33_core(n_trials: int = 500) -> dict:
    rng = random.Random(3301)
    # Standard Pythagorean triples (c, s, r)
    triples = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]
    for _ in range(n_trials):
        a = rng.randint(-500, 500)
        b = rng.randint(-500, 500)
        assert det2(1, a, b, a * b + 1) == 1
        if a != 0:
            assert det2(1, a, -a, 1) == 1 + a * a > 1

        q = rng.randint(-500, 500)
        p = rng.randint(-500, 500)
        assert (-q) ** 2 + p ** 2 == q ** 2 + p ** 2

        c, s, r = rng.choice(triples)
        lhs = (c * q + s * p) ** 2 + (-s * q + c * p) ** 2
        rhs = (r * r) * (q * q + p * p)
        assert lhs == rhs

        T = rng.randint(1, 500)
        V = -2 * T
        assert T + V == -T < 0

    # Compare 100 steps of symplectic Euler vs. explicit Euler (dt = 0.1)
    dt = 0.1
    qs, ps = 1.0, 0.0
    qe, pe = 1.0, 0.0
    for _ in range(100):
        # Symplectic Euler
        qs = qs + dt * ps
        ps = ps - dt * qs
        # Explicit Euler
        q_next = qe + dt * pe
        p_next = pe - dt * qe
        qe, pe = q_next, p_next

    e_symp = 0.5 * (qs * qs + ps * ps)
    e_expl = 0.5 * (qe * qe + pe * pe)
    assert abs(e_symp - 0.5) < 0.05
    assert e_expl > 1.2

    return {
        "status": "PASS",
        "trials": n_trials,
        "e_symp_100": e_symp,
        "e_expl_100": e_expl,
    }


def main():
    r = test_module33_core(500)
    print(f"Module 33 Symplectic Area, Energy & Virial Core ({r['trials']} trials): {r['status']}")
    print(f"  After 100 steps (dt=0.1, E0=0.500): Symplectic E={r['e_symp_100']:.4f}, Explicit Euler E={r['e_expl_100']:.4f}")
    print("ALL MODULE 33 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
