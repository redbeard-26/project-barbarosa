#!/usr/bin/env python3
"""
Project Barbarosa — Q04 Companion Bridge Test
Verifies every theorem in `formal/proposals/2027-01-01/Q04_ClockSlowingGap.lean`
using exact rational arithmetic (`fractions.Fraction`) and floating-point checks
in weak-field solar-system regimes (Mercury, Earth, Sun surface, and randomized trials).

Reports negative results honestly:
  Linear trace-reversed adjugate dressing matches O(u) GR (γ = 1, Cassini/Shapiro)
  but predicts β = 1/2 instead of GR's β = 1 at O(u²), giving a +1/6 (+16.67%)
  excess perihelion precession ruled out by Mercury observations.
"""

from fractions import Fraction
import random


def g00_lin_num(num: int, den: int) -> int:
    return (den - num) ** 2


def g00_iso_num(num: int, den: int) -> int:
    return (2 * den - num) ** 2


def g00_iso_den(num: int, den: int) -> int:
    return (2 * den + num) ** 2


def g00_ppn_num(num: int, den: int, beta_num: int, beta_den: int) -> int:
    return beta_den * (den * den - 2 * num * den) + 2 * beta_num * num * num


def perihelion_num(gN: int, bN: int, q: int) -> int:
    return 2 * q + 2 * gN - bN


def perihelion_den(q: int) -> int:
    return 3 * q


def run_exact_trials(seed: int = 2027010104, n_trials: int = 600) -> dict:
    rng = random.Random(seed)
    failures = []

    for i in range(n_trials):
        den = rng.randint(5, 500)
        num = rng.randint(1, den - 1)  # sub-horizon 0 < u < 1
        num2 = rng.randint(num + 1, den) if num + 1 < den else None

        # 1. g00_lin_exact_expansion
        if g00_lin_num(num, den) != den * den - 2 * num * den + num * num:
            failures.append(("g00_lin_exact_expansion", num, den))

        # 2. g00_lin_pins_beta_half
        if g00_ppn_num(num, den, 1, 2) != 2 * g00_lin_num(num, den):
            failures.append(("g00_lin_pins_beta_half", num, den))

        # 3. g00_gr_minus_lin_eq_u_sq
        if g00_ppn_num(num, den, 1, 1) - g00_lin_num(num, den) != num * num:
            failures.append(("g00_gr_minus_lin_eq_u_sq", num, den))

        # 4. g00_iso_matches_gr_to_u2
        lhs_iso = g00_iso_num(num, den) * (den * den) - g00_ppn_num(num, den, 1, 1) * g00_iso_den(num, den)
        rhs_iso = -2 * (num ** 3) * (3 * den + num)
        if lhs_iso != rhs_iso:
            failures.append(("g00_iso_matches_gr_to_u2", num, den))

        # 5. g00_iso_minus_lin_exact
        lhs_gap = g00_iso_num(num, den) * (den * den) - g00_lin_num(num, den) * g00_iso_den(num, den)
        rhs_gap = (num ** 2) * (4 * den * den - 2 * num * den - num * num)
        if lhs_gap != rhs_gap:
            failures.append(("g00_iso_minus_lin_exact", num, den))

        # 6. perihelion_error_from_beta
        bN = rng.randint(-100, 100)
        q = rng.randint(1, 100)
        if perihelion_num(q, bN, q) - perihelion_den(q) != q - bN:
            failures.append(("perihelion_error_from_beta", bN, q))

        # 7. null_echo_lin_matches_gamma_one
        if (den + num) * den - (den + 2 * num) * (den - num) != 2 * num * num:
            failures.append(("null_echo_lin_matches_gamma_one", num, den))

        # 8. null_echo_iso_matches_gamma_one
        lhs_null_iso = (2 * den + num) ** 3 - 4 * (den + 2 * num) * (2 * den - num) * den
        rhs_null_iso = 14 * num * num * den + num ** 3
        if lhs_null_iso != rhs_null_iso:
            failures.append(("null_echo_iso_matches_gamma_one", num, den))

        # 9. clock slowing monotonicity
        if num2 is not None and num2 < den:
            if not (g00_lin_num(num2, den) < g00_lin_num(num, den)):
                failures.append(("clock_slowing_lin_monotone", num, num2, den))
            if not (g00_iso_num(num2, den) < g00_iso_num(num, den)):
                failures.append(("clock_slowing_iso_num_monotone", num, num2, den))

    # Concrete checks
    assert g00_lin_num(1, 4) == 9 and g00_ppn_num(1, 4, 1, 1) == 10
    assert g00_iso_num(1, 4) * 16 - g00_ppn_num(1, 4, 1, 1) * g00_iso_den(1, 4) == -26
    assert Fraction(perihelion_num(2, 2, 2), perihelion_den(2)) == Fraction(1, 1)
    assert Fraction(perihelion_num(2, 1, 2), perihelion_den(2)) == Fraction(7, 6)
    assert Fraction(perihelion_num(-2, 1, 2), perihelion_den(2)) == Fraction(-1, 6)

    return {"seed": seed, "n_trials": n_trials, "failures": failures}


def solar_system_numeric_audit() -> list[dict]:
    """Compare fractional O(u²) clock-slowing residuals across weak-field potentials."""
    regimes = [
        ("Earth surface", 6.95e-10),
        ("Mercury perihelion", 3.19e-8),
        ("Sun surface", 2.12e-6),
        ("Toy weak-field (u=1e-2)", 1.0e-2),
        ("Stronger field (u=0.25)", 0.25),
    ]
    rows = []
    for name, u in regimes:
        g00_lin = (1.0 - u) ** 2
        g00_iso = ((2.0 - u) / (2.0 + u)) ** 2
        g00_gr_u2 = 1.0 - 2.0 * u + 2.0 * u * u
        err_lin = abs(g00_lin - g00_iso)
        err_gr_u2 = abs(g00_gr_u2 - g00_iso)
        rows.append({
            "regime": name,
            "u": u,
            "err_lin_vs_iso": err_lin,
            "err_gr_u2_vs_iso": err_gr_u2,
            "ratio_lin_to_u2": err_lin / (u * u),
        })
    return rows


def main() -> None:
    res = run_exact_trials()
    print("=== Q04 Lean 4 Bridge Test (Exact Rational / Integer Identities) ===")
    print(f"Seed: {res['seed']} | Randomized trials: {res['n_trials']} | Failures: {len(res['failures'])}")
    if res["failures"]:
        for f in res["failures"][:10]:
            print("  FAIL:", f)
        raise SystemExit(1)

    p_gr = Fraction(perihelion_num(2, 2, 2), perihelion_den(2))
    p_lin = Fraction(perihelion_num(2, 1, 2), perihelion_den(2))
    p_nord = Fraction(perihelion_num(-2, 1, 2), perihelion_den(2))
    print("\n=== PPN (γ, β) Perihelion Precession Factor P = (2 + 2γ - β)/3 ===")
    print(f"  GR (γ=1, β=1):                {p_gr}  (PASS — matches Mercury 42.98\"/century baseline)")
    print(f"  Linear adjugate (γ=1, β=1/2): {p_lin}  (FAIL — excess +{p_lin - p_gr} = +16.67%, ruled out by Mercury)")
    print(f"  Nordström scalar (γ=-1,β=1/2):{p_nord} (FAIL — wrong sign)")

    print("\n=== Weak-Field g_00 Error vs Exact Isotropic Schwarzschild ((2-u)/(2+u))² ===")
    print(f"  {'Regime':<25} {'u':>10} {'|lin-iso|':>13} {'|GR_u2-iso|':>13} {'|lin-iso|/u²':>13}")
    for row in solar_system_numeric_audit():
        print(
            f"  {row['regime']:<25} {row['u']:>10.2e} "
            f"{row['err_lin_vs_iso']:>13.3e} {row['err_gr_u2_vs_iso']:>13.3e} "
            f"{row['ratio_lin_to_u2']:>13.4f}"
        )

    print("\n=== Honest Verdict: PARTIAL (Negative Result at O(u²)) ===")
    print("  1. Linear adjugate dressing PASSES O(u) (γ=1, Cassini/Shapiro echo).")
    print("  2. Linear adjugate dressing FAILS O(u²) (β=1/2 ≠ 1, perihelion 7/6 ≠ 1).")
    print("  3. Cayley/Padé isotropic resummation a_iso(u) = (2-u)/(2+u) PASSES O(u²)")
    print("     (γ=1, β=1, residual strictly O(u³) = -2u³(3+u)/(2+u)²).")
    print("  4. Lean 4 file is DRAFT; no local Lean compiler is installed in this sandbox.")


if __name__ == "__main__":
    main()
