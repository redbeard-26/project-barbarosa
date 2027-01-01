#!/usr/bin/env python3
"""
Project Barbarosa — Module 24 Python Bridge Test
Companion numerical & exact-integer verification for:
  Module24_CKMTrineUnitarityAndJarlskogCore.lean
Questions: Q20 (CKM Trine Mixing), Q19 (S3 Transport), Q21 (Jarlskog CP)

NOTE: Validates algebraic identities numerically and with exact integers/rationals.
Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import math
import random


def area2(u, v):
    return u[0] * v[1] - u[1] * v[0]


def jarlskog(c12, s12, c23, s23, c13, s13, sin_delta):
    return c12 * s12 * c23 * s23 * (c13 * c13) * s13 * sin_delta


def test_part_24a_trine() -> dict:
    t4, r4 = 3, 1
    assert t4 + r4 == 4 and t4 == 3 * r4
    mat = [[2, 3, 3], [3, 2, 3], [3, 3, 2]]
    for row in mat:
        assert sum(row) == 8
    for col in range(3):
        assert sum(mat[r][col] for r in range(3)) == 8
    trace = sum(mat[i][i] for i in range(3))
    assert trace * 4 == t4 * 8
    for i in range(3):
        assert sum(mat[i][j] for j in range(3) if j != i) == 6
    return {"status": "PASS", "trace_over_8": trace / 8.0}


def test_part_24b_jarlskog_and_triangle(n_trials: int = 500) -> dict:
    rng = random.Random(2401)
    for _ in range(n_trials):
        c12, s12, c23, s23, c13, s13, sd = (rng.randint(-50, 50) for _ in range(7))
        assert jarlskog(c12, s12, c23, s23, c13, s13, 0) == 0
        assert jarlskog(c12, 0, c23, s23, c13, s13, sd) == 0
        assert jarlskog(c12, s12, c23, 0, c13, s13, sd) == 0
        assert jarlskog(c12, s12, c23, s23, c13, 0, sd) == 0
        assert jarlskog(c12, s12, c23, s23, c13, s13, -sd) == -jarlskog(
            c12, s12, c23, s23, c13, s13, sd
        )
        assert jarlskog(c12, s12, c23, s23, c13, -s13, -sd) == jarlskog(
            c12, s12, c23, s23, c13, s13, sd
        )

        # Unitarity triangle closure area invariance
        z1 = (rng.randint(-500, 500), rng.randint(-500, 500))
        z2 = (rng.randint(-500, 500), rng.randint(-500, 500))
        z3 = (-(z1[0] + z2[0]), -(z1[1] + z2[1]))
        assert area2(z1, z2) == area2(z2, z3) == area2(z3, z1)

    # Concrete v3 CKM Trine benchmark check (from Q20 doc)
    s12, s23, s13 = 0.225239, 0.0418826, 0.00367573
    delta_deg = 65.913
    c12 = math.sqrt(1.0 - s12 * s12)
    c23 = math.sqrt(1.0 - s23 * s23)
    c13 = math.sqrt(1.0 - s13 * s13)
    j_pred = jarlskog(c12, s12, c23, s23, c13, s13, math.sin(math.radians(delta_deg)))
    j_doc = 3.08151e-5
    rel_err_pct = abs(j_pred - j_doc) / j_doc * 100.0
    assert rel_err_pct < 0.05, f"Jarlskog benchmark mismatch: {j_pred} vs {j_doc}"

    return {
        "status": "PASS",
        "trials": n_trials,
        "J_computed": j_pred,
        "J_doc_v3": j_doc,
        "rel_err_pct": rel_err_pct,
    }


def main():
    r24a = test_part_24a_trine()
    r24b = test_part_24b_jarlskog_and_triangle(500)
    print(f"Part 24A (Trine doubly-stochastic ledger, trace={r24a['trace_over_8']}): {r24a['status']}")
    print(f"Part 24B (Jarlskog & unitarity triangle, {r24b['trials']} trials): {r24b['status']}")
    print(
        f"  CKM v3 benchmark J = {r24b['J_computed']:.6e} "
        f"(Q20 doc {r24b['J_doc_v3']:.6e}, rel err {r24b['rel_err_pct']:.4f}%)"
    )
    print("ALL MODULE 24 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
