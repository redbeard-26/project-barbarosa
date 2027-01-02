#!/usr/bin/env python3
"""
Project Barbarosa — Module 39 Python Bridge Test
Exact integer verification for:
  Module39_DiscreteGaussBonnetAndEulerCharCore.lean
Questions: Q04/Q06 (Discrete Geometry & Curvature), Q01/Q02 (Local Invariance)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import random


PLATONICS = {
    "tetrahedron": (4, 6, 4, 3, 3, 60),
    "cube": (8, 12, 6, 4, 3, 90),
    "octahedron": (6, 12, 8, 3, 4, 60),
    "dodecahedron": (20, 30, 12, 5, 3, 108),
    "icosahedron": (12, 30, 20, 3, 5, 60),
}


def euler(V, E, F):
    return V - E + F


def main():
    for name, (V, E, F, p, q, alpha) in PLATONICS.items():
        assert euler(V, E, F) == 2, f"{name} Euler failed"
        assert p * F == 2 * E and q * V == 2 * E, f"{name} handshaking failed"
        defect = V * (360 - q * alpha)
        assert defect == 720, f"{name} Gauss-Bonnet defect={defect}"

    rng = random.Random(3901)
    for _ in range(500):
        V, E, F = rng.randint(1, 500), rng.randint(1, 500), rng.randint(1, 500)
        chi = euler(V, E, F)
        assert euler(V + 1, E + 1, F) == chi
        assert euler(V, E + 1, F + 1) == chi
        assert euler(V + 1, E + 3, F + 2) == chi
        m, n = rng.randint(1, 200), rng.randint(1, 200)
        assert euler(m * n, 2 * m * n, m * n) == 0

    print("Module 39 Discrete Gauss-Bonnet / Euler Characteristic Core (5 Platonic + 500 trials): PASS")
    print("ALL MODULE 39 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
