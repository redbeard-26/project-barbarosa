#!/usr/bin/env python3
"""
Project Barbarosa — Module 23 Python Bridge Test
Companion numerical & exact-rational verification for:
  Module23_UnifiedColorFamilyAndKoideCore.lean
Questions: Q19 (SU(3)_color vs SU(3)_family Guardrail) & Q20 (Generalized Koide Q_f)

NOTE: Validates algebraic identities numerically and with exact `fractions.Fraction`.
Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

from fractions import Fraction
import math
import random


def shift3(v):
    return (v[2], v[0], v[1])


def color_shift(state):
    c, g = state
    return (shift3(c), g)


def family_shift(state):
    c, g = state
    return (c, shift3(g))


def is_colorless(state):
    return state[0] == (0, 0, 0)


def test_part_23a_color_family_guardrail(n_trials: int = 500) -> dict:
    rng = random.Random(2301)
    for _ in range(n_trials):
        c = tuple(rng.randint(-100, 100) for _ in range(3))
        g = tuple(rng.randint(-100, 100) for _ in range(3))
        s = (c, g)

        # Exact commutation [colorShift, familyShift] = 0
        assert color_shift(family_shift(s)) == family_shift(color_shift(s))

        # Order 3 for both independent actions
        assert color_shift(color_shift(color_shift(s))) == s
        assert family_shift(family_shift(family_shift(s))) == s

        # Color rotation fixes generation slot
        assert color_shift(s)[1] == g

        # Colorless singlet preservation & no mixing
        singlet = ((0, 0, 0), g)
        assert is_colorless(family_shift(singlet))
        if c != (0, 0, 0):
            assert not is_colorless(family_shift(s))

    return {"status": "PASS", "trials": n_trials}


def test_part_23b_generalized_koide_q(n_trials: int = 500) -> dict:
    rng = random.Random(2302)

    rho_sq = {
        "lepton": Fraction(2, 1),
        "down": Fraction(54, 19),
        "up": Fraction(54, 35),
        "neutrino": Fraction(3, 1),
    }
    expected_q = {
        "lepton": Fraction(2, 3),
        "down": Fraction(46, 57),
        "up": Fraction(62, 105),
        "neutrino": Fraction(5, 6),
    }

    q_exact = {}
    for sector, r2 in rho_sq.items():
        q = (2 + r2) / 6
        assert q == expected_q[sector], f"{sector}: {q} != {expected_q[sector]}"
        q_exact[sector] = q

    assert q_exact["up"] < q_exact["lepton"] < q_exact["down"] < q_exact["neutrino"]

    # Numerical harmonic verification across 500 random phases delta in [0, 2*pi)
    max_err = 0.0
    for _ in range(n_trials):
        delta = rng.uniform(0.0, 2.0 * math.pi)
        u = [2.0 * math.cos(2.0 * math.pi * k / 3.0 + delta) for k in range(3)]
        assert abs(sum(u)) < 1e-12
        assert abs(sum(x * x for x in u) - 6.0) < 1e-12

        for sector, r2 in rho_sq.items():
            r = math.sqrt(float(r2))
            a = [2.0 + r * x for x in u]
            q_num = sum(x * x for x in a) / (sum(a) ** 2)
            err = abs(q_num - float(expected_q[sector]))
            if err > max_err:
                max_err = err
            assert err < 1e-12, f"Sector {sector} Koide err too large: {err}"

    return {
        "status": "PASS",
        "trials": n_trials,
        "max_err": max_err,
        "Q_exact": {k: str(v) for k, v in q_exact.items()},
    }


def main():
    r23a = test_part_23a_color_family_guardrail(500)
    r23b = test_part_23b_generalized_koide_q(500)
    print(f"Part 23A (Q19 color-family guardrail, {r23a['trials']} trials): {r23a['status']}")
    print(
        f"Part 23B (Q20 generalized Koide Q_f, {r23b['trials']} trials): {r23b['status']} "
        f"(max numerical err = {r23b['max_err']:.3e})"
    )
    for k, v in r23b["Q_exact"].items():
        print(f"  Q_{k} = {v} ({float(Fraction(v)):.6f})")
    print("ALL MODULE 23 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
