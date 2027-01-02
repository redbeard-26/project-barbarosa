#!/usr/bin/env python3
"""
Project Barbarosa — Module 36 Python Bridge Test
Exact Gaussian-integer verification for:
  Module36_PauliSU2CliffordAndCasimirCore.lean
Questions: Q12/Q18 (Lie Algebra / Spin-1/2), Q11/Q13 (Quantum Observables)

NOTE: Does NOT replace a live Lean 4 kernel check at https://live.lean-lang.org/.
"""

ZERO = (0, 0)
ONE = (1, 0)
NEG1 = (-1, 0)
I = (0, 1)
NEGI = (0, -1)
TWO_I = (0, 2)


def c_add(z, w):
    return (z[0] + w[0], z[1] + w[1])


def c_sub(z, w):
    return (z[0] - w[0], z[1] - w[1])


def c_mul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def m_add(X, Y):
    return tuple(c_add(a, b) for a, b in zip(X, Y))


def m_sub(X, Y):
    return tuple(c_sub(a, b) for a, b in zip(X, Y))


def m_mul(X, Y):
    return (
        c_add(c_mul(X[0], Y[0]), c_mul(X[1], Y[2])),
        c_add(c_mul(X[0], Y[1]), c_mul(X[1], Y[3])),
        c_add(c_mul(X[2], Y[0]), c_mul(X[3], Y[2])),
        c_add(c_mul(X[2], Y[1]), c_mul(X[3], Y[3])),
    )


def m_scale(s, X):
    return tuple(c_mul(s, a) for a in X)


def m_trace(X):
    return c_add(X[0], X[3])


def m_det(X):
    return c_sub(c_mul(X[0], X[3]), c_mul(X[1], X[2]))


def comm(X, Y):
    return m_sub(m_mul(X, Y), m_mul(Y, X))


def anticomm(X, Y):
    return m_add(m_mul(X, Y), m_mul(Y, X))


M_ZERO = (ZERO, ZERO, ZERO, ZERO)
M_ID = (ONE, ZERO, ZERO, ONE)
SIGMA_X = (ZERO, ONE, ONE, ZERO)
SIGMA_Y = (ZERO, NEGI, I, ZERO)
SIGMA_Z = (ONE, ZERO, ZERO, NEG1)


def main():
    assert m_mul(SIGMA_X, SIGMA_X) == M_ID
    assert m_mul(SIGMA_Y, SIGMA_Y) == M_ID
    assert m_mul(SIGMA_Z, SIGMA_Z) == M_ID

    assert m_trace(SIGMA_X) == ZERO
    assert m_trace(SIGMA_Y) == ZERO
    assert m_trace(SIGMA_Z) == ZERO

    assert m_det(SIGMA_X) == NEG1
    assert m_det(SIGMA_Y) == NEG1
    assert m_det(SIGMA_Z) == NEG1

    assert comm(SIGMA_X, SIGMA_Y) == m_scale(TWO_I, SIGMA_Z)
    assert comm(SIGMA_Y, SIGMA_Z) == m_scale(TWO_I, SIGMA_X)
    assert comm(SIGMA_Z, SIGMA_X) == m_scale(TWO_I, SIGMA_Y)

    jac = m_add(
        m_add(comm(SIGMA_X, comm(SIGMA_Y, SIGMA_Z)), comm(SIGMA_Y, comm(SIGMA_Z, SIGMA_X))),
        comm(SIGMA_Z, comm(SIGMA_X, SIGMA_Y)),
    )
    assert jac == M_ZERO

    assert anticomm(SIGMA_X, SIGMA_Y) == M_ZERO
    assert anticomm(SIGMA_Y, SIGMA_Z) == M_ZERO
    assert anticomm(SIGMA_Z, SIGMA_X) == M_ZERO

    casimir = m_add(m_add(m_mul(SIGMA_X, SIGMA_X), m_mul(SIGMA_Y, SIGMA_Y)), m_mul(SIGMA_Z, SIGMA_Z))
    assert casimir == m_scale((3, 0), M_ID)

    print("Module 36 Pauli / su(2) / Clifford / Casimir Core (13 exact identities): PASS")
    print("ALL MODULE 36 BRIDGE TESTS PASSED.")


if __name__ == "__main__":
    main()
