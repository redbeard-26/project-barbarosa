"""
Project Barbarosa — Q15 Companion Bridge Test
Bridges formal/proposals/2027-01-01/Q15_StrongForceGap.lean to exact Python arithmetic
and SU(3) Haar numerical checks. Reports negative results / breakdown regimes honestly.

Run: python3 experiments/q15_lean_bridge_test.py
"""

from __future__ import annotations

import math
import random
from fractions import Fraction


# ---------------------------------------------------------------------------
# Part A: Exact Z_3 = Z(SU(3)_c) Eisenstein integer checks
# ---------------------------------------------------------------------------
class Eisenstein:
    """a + b*omega with omega^2 = -1 - omega."""

    def __init__(self, a: int, b: int) -> None:
        self.a = a
        self.b = b

    def __add__(self, other: "Eisenstein") -> "Eisenstein":
        return Eisenstein(self.a + other.a, self.b + other.b)

    def __mul__(self, other: "Eisenstein") -> "Eisenstein":
        return Eisenstein(
            self.a * other.a - self.b * other.b,
            self.a * other.b + self.b * other.a - self.b * other.b,
        )

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Eisenstein) and self.a == other.a and self.b == other.b

    def __repr__(self) -> str:
        return f"Eisenstein({self.a}, {self.b})"


ZERO = Eisenstein(0, 0)
ONE = Eisenstein(1, 0)
OMEGA = Eisenstein(0, 1)
OMEGA_SQ = Eisenstein(-1, -1)


def z3_phase(k: int) -> Eisenstein:
    m = k % 3
    if m == 0:
        return ONE
    if m == 1:
        return OMEGA
    return OMEGA_SQ


def z3_average(charge: int, x: Eisenstein) -> Eisenstein:
    m = charge % 3
    return z3_phase(0) * x + z3_phase(m) * x + z3_phase((2 * m) % 3) * x


def test_part_a_z3_trapping(rng: random.Random, trials: int = 500) -> dict:
    assert OMEGA * OMEGA == OMEGA_SQ
    assert OMEGA_SQ * OMEGA == ONE
    assert ONE + OMEGA + OMEGA_SQ == ZERO

    for _ in range(trials):
        x = Eisenstein(rng.randint(-50, 50), rng.randint(-50, 50))
        q = rng.randint(0, 30)
        avg = z3_average(q, x)
        if q % 3 == 0:
            assert avg == x + x + x, f"Singlet failed for q={q}, x={x}: {avg}"
        else:
            assert avg == ZERO, f"Non-singlet failed to cancel for q={q}, x={x}: {avg}"
        assert z3_average(1, x) == ZERO
        assert z3_average(2, x) == ZERO
        assert z3_average(1 + 2, x) == x + x + x
        assert z3_average(1 + 1 + 1, x) == x + x + x

    return {"trials": trials, "status": "PASS", "max_residual": 0}


# ---------------------------------------------------------------------------
# Part B: Exact Creutz Ratio Cancellation & Area vs. Perimeter Law
# ---------------------------------------------------------------------------
def wilson_factorized(c0: Fraction, s: Fraction, u: Fraction, R: int, T: int) -> Fraction:
    return c0 * (s ** (2 * (R + T))) * (u ** (R * T))


def test_part_b_creutz_ratio(rng: random.Random, trials: int = 500) -> dict:
    for _ in range(trials):
        c0 = Fraction(rng.randint(1, 7), rng.randint(1, 5))
        s = Fraction(rng.randint(1, 9), rng.randint(2, 11))
        beta = Fraction(rng.randint(1, 5), rng.randint(1, 3))
        u = beta / Fraction(18, 1)  # SU(3) leading strong-coupling u = beta / (2 * N_c^2)
        R = rng.randint(1, 5)
        T = rng.randint(1, 5)

        lhs = wilson_factorized(c0, s, u, R + 1, T + 1) * wilson_factorized(c0, s, u, R, T)
        rhs = u * wilson_factorized(c0, s, u, R + 1, T) * wilson_factorized(c0, s, u, R, T + 1)
        assert lhs == rhs

        # Null control: pure perimeter law (u = 1) => Creutz ratio == 1
        lhs_p = wilson_factorized(c0, s, Fraction(1), R + 1, T + 1) * wilson_factorized(c0, s, Fraction(1), R, T)
        rhs_p = wilson_factorized(c0, s, Fraction(1), R + 1, T) * wilson_factorized(c0, s, Fraction(1), R, T + 1)
        assert lhs_p == rhs_p

        # Area additivity
        R2 = rng.randint(1, 5)
        assert (R + R2) * T == R * T + R2 * T

    return {"trials": trials, "status": "PASS", "max_residual": 0}


# ---------------------------------------------------------------------------
# Part C: Strict Area-Law Decay & SU(3) Haar Single-Plaquette Check
# ---------------------------------------------------------------------------
def random_su3(rng: random.Random) -> list[list[complex]]:
    """Sample a Haar-random SU(3) matrix via complex Ginibre + Gram-Schmidt."""
    def dot(v1, v2):
        return sum(a.conjugate() * b for a, b in zip(v1, v2))

    def norm(v):
        return math.sqrt(sum(abs(a) ** 2 for a in v))

    def gauss_c():
        return complex(rng.gauss(0.0, 1.0), rng.gauss(0.0, 1.0))

    cols = [[gauss_c() for _ in range(3)] for _ in range(3)]
    ortho = []
    for c in cols:
        v = c[:]
        for q in ortho:
            proj = dot(q, v)
            v = [vi - proj * qi for vi, qi in zip(v, q)]
        n = norm(v)
        ortho.append([vi / n for vi in v])

    # Build matrix with orthonormal columns
    M = [[ortho[j][i] for j in range(3)] for i in range(3)]
    # Fix determinant to 1 by scaling last column by det^*
    det = (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )
    phase = det.conjugate() / abs(det)
    for i in range(3):
        M[i][2] *= phase
    return M


def trace_3x3(M: list[list[complex]]) -> complex:
    return M[0][0] + M[1][1] + M[2][2]


def test_part_c_su3_haar_single_plaquette(rng: random.Random, samples: int = 20000) -> dict:
    """
    Numerically evaluates the exact single-plaquette SU(3) normalized Wilson expectation
    < (1/3) Re Tr(U) >_beta = int Re Tr(U)/3 * exp((beta/3) Re Tr(U)) dU / Z(beta)
    and compares against the leading strong-coupling formula beta / 18.
    HONEST NEGATIVE CHECK: reports the breakdown as beta increases toward weak coupling.
    """
    traces = [trace_3x3(random_su3(rng)) for _ in range(samples)]
    re_tr = [t.real for t in traces]

    # Check exact Haar orthogonality < |Tr(U)|^2 > = 1 and < Tr(U) > = 0
    mean_re_tr = sum(re_tr) / samples
    mean_abs_sq = sum(abs(t) ** 2 for t in traces) / samples

    results = []
    for beta in [0.5, 1.0, 2.0, 4.0, 6.0]:
        ws = [math.exp((beta / 3.0) * x) for x in re_tr]
        Z = sum(ws)
        num = sum((x / 3.0) * w for x, w in zip(re_tr, ws))
        exact_mc = num / Z
        sc_lead = beta / 18.0
        rel_err = abs(exact_mc - sc_lead) / max(exact_mc, 1e-12)
        results.append({
            "beta": beta,
            "haar_mc": round(exact_mc, 5),
            "sc_beta_over_18": round(sc_lead, 5),
            "rel_err_pct": round(100.0 * rel_err, 2),
        })

    # Honest negative check: at beta = 6.0 (near QCD crossover), leading SC deviates > 25%
    breakdown_observed = results[-1]["rel_err_pct"] > 25.0

    return {
        "samples": samples,
        "haar_mean_re_tr": round(mean_re_tr, 5),
        "haar_mean_abs_tr_sq": round(mean_abs_sq, 5),
        "comparison": results,
        "honest_negative_sc_breakdown_at_beta_6": breakdown_observed,
    }


def main() -> None:
    rng = random.Random(20270101)
    a = test_part_a_z3_trapping(rng)
    b = test_part_b_creutz_ratio(rng)
    c = test_part_c_su3_haar_single_plaquette(rng)

    print("=== Q15 Lean 4 Bridge Test (2027-01-01) ===")
    print(f"[Part A] Z_3 Eisenstein trapping: {a}")
    print(f"[Part B] Creutz ratio & area law: {b}")
    print(f"[Part C] SU(3) Haar single plaquette (samples={c['samples']}):")
    print(f"         <Re Tr U>_0 = {c['haar_mean_re_tr']} (exact 0), "
          f"<|Tr U|^2>_0 = {c['haar_mean_abs_tr_sq']} (exact 1)")
    for row in c["comparison"]:
        print(
            f"         beta={row['beta']:>3.1f}: Haar MC={row['haar_mc']:.5f}, "
            f"beta/18={row['sc_beta_over_18']:.5f}, rel_err={row['rel_err_pct']:.2f}%"
        )
    print(
        "[NEGATIVE/LIMIT] Leading strong-coupling beta/18 breaks down at beta=6.0: "
        f"{c['honest_negative_sc_breakdown_at_beta_6']} "
        "(expected: O(beta^2) / higher-order character terms dominate as beta -> infinity)."
    )


if __name__ == "__main__":
    main()
