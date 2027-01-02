#!/usr/bin/env python3
"""
Project Barbarosa — Module 41 Python Bridge Test
Exact integer verification for:
  Module41_NoetherRotationSO3AndAngularMomentumCore.lean
Questions: Q12/Q18 (so(3) Lie Algebra & Spin-1 Casimir), Q01/Q02/Q04 (3D Invariance)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

import random


def m_add(A, B):
    return [[A[r][c] + B[r][c] for c in range(3)] for r in range(3)]


def m_sub(A, B):
    return [[A[r][c] - B[r][c] for c in range(3)] for r in range(3)]


def m_neg(A):
    return [[-A[r][c] for c in range(3)] for r in range(3)]


def m_trans(A):
    return [[A[c][r] for c in range(3)] for r in range(3)]


def m_mul(A, B):
    return [[sum(A[r][k] * B[k][c] for k in range(3)) for c in range(3)] for r in range(3)]


def m_vec(A, v):
    return tuple(sum(A[r][c] * v[c] for c in range(3)) for r in range(3))


def v_dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def comm(A, B):
    return m_sub(m_mul(A, B), m_mul(B, A))


M_ZERO = [[0] * 3 for _ in range(3)]
M_ID = [[1 if r == c else 0 for c in range(3)] for r in range(3)]
LX = [[0, 0, 0], [0, 0, -1], [0, 1, 0]]
LY = [[0, 0, 1], [0, 0, 0], [-1, 0, 0]]
LZ = [[0, -1, 0], [1, 0, 0], [0, 0, 0]]


def main():
    for L in (LX, LY, LZ):
        assert m_trans(L) == m_neg(L)
        assert sum(L[i][i] for i in range(3)) == 0

    assert comm(LX, LY) == LZ
    assert comm(LY, LZ) == LX
    assert comm(LZ, LX) == LY

    jac = m_add(m_add(comm(LX, comm(LY, LZ)), comm(LY, comm(LZ, LX))), comm(LZ, comm(LX, LY)))
    assert jac == M_ZERO

    cas = m_add(m_add(m_mul(LX, LX), m_mul(LY, LY)), m_mul(LZ, LZ))
    assert cas == [[-2 * x for x in row] for row in M_ID]

    rng = random.Random(4101)
    for _ in range(500):
        v = tuple(rng.randint(-1000, 1000) for _ in range(3))
        for L in (LX, LY, LZ):
            assert v_dot(v, m_vec(L, v)) == 0

    print("Module 41 so(3) / Spin-1 Casimir / Norm Preservation Core (10 checks + 500 trials): PASS")
    print("ALL MODULE 41 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
