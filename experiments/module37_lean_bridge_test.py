#!/usr/bin/env python3
"""
Project Barbarosa — Module 37 Python Bridge Test
Exact Gaussian-integer verification for:
  Module37_DiracGammaCliffordAndLorentzCore.lean
Questions: Q12/Q18 (Spinors / Clifford Algebra), Q03 (Minkowski Signature)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

Z = (0, 0)
O = (1, 0)
N = (-1, 0)
I = (0, 1)
NI = (0, -1)


def c_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def c_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def m_add(X, Y):
    return [[c_add(X[r][c], Y[r][c]) for c in range(4)] for r in range(4)]


def m_scale(s, X):
    return [[c_mul(s, X[r][c]) for c in range(4)] for r in range(4)]


def m_mul(X, Y):
    out = []
    for r in range(4):
        row = []
        for c in range(4):
            acc = Z
            for k in range(4):
                acc = c_add(acc, c_mul(X[r][k], Y[k][c]))
            row.append(acc)
        out.append(row)
    return out


def m_trace(X):
    acc = Z
    for i in range(4):
        acc = c_add(acc, X[i][i])
    return acc


def anticomm(X, Y):
    return m_add(m_mul(X, Y), m_mul(Y, X))


M_ZERO = [[Z] * 4 for _ in range(4)]
M_ID = [[O if r == c else Z for c in range(4)] for r in range(4)]
M_NEG_ID = m_scale(N, M_ID)

G0 = [[O, Z, Z, Z], [Z, O, Z, Z], [Z, Z, N, Z], [Z, Z, Z, N]]
G1 = [[Z, Z, Z, O], [Z, Z, O, Z], [Z, N, Z, Z], [N, Z, Z, Z]]
G2 = [[Z, Z, Z, NI], [Z, Z, I, Z], [Z, I, Z, Z], [NI, Z, Z, Z]]
G3 = [[Z, Z, O, Z], [Z, Z, Z, N], [N, Z, Z, Z], [Z, O, Z, Z]]
G5 = m_scale(I, m_mul(m_mul(G0, G1), m_mul(G2, G3)))


def main():
    assert m_mul(G0, G0) == M_ID
    assert m_mul(G1, G1) == M_NEG_ID
    assert m_mul(G2, G2) == M_NEG_ID
    assert m_mul(G3, G3) == M_NEG_ID

    gammas = [G0, G1, G2, G3]
    for a in range(4):
        for b in range(a + 1, 4):
            assert anticomm(gammas[a], gammas[b]) == M_ZERO

    assert m_mul(G5, G5) == M_ID
    for g in gammas:
        assert anticomm(G5, g) == M_ZERO

    for g in gammas + [G5]:
        assert m_trace(g) == Z

    print("Module 37 Dirac Gamma / Clifford / gamma5 Core (13 exact theorem checks): PASS")
    print("ALL MODULE 37 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
