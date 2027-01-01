"""
Project Barbarosa — Q10 Born Rule Gap Python Bridge Test
File: experiments/q10_lean_bridge_test.py

Maps directly to pure Lean 4 core proposal:
  formal/proposals/2027-01-01/Q10_BornRuleGap.lean

Checks:
  - Part A: Scaled-integer Herm2 effect algebra, exact 3D Lagrange identity,
            and Born trace positivity for PSD operators (500 randomized trials).
  - Part B: Busch-style basis decomposition and linear trace representation
            uniqueness (500 randomized trials).
  - Part C (NEGATIVE RESULT / COUNTERMODEL): Bell's (1966) dim-2 projective-only
            countermodel `bellSign` satisfies antipodal projective-pair additivity
            on 500/500 random directions, yet FAILS the valid 3-outcome integer-scaled
            POVM (trine0 + trine1 + trine2 = idE 3, sum = 2 != 1).
  - Part D: Exact natural-exponent uniqueness `3^p + 4^p = 5^p <-> p = 2` across
            p in [0, 30] plus continuous real-exponent p != 2 residual sweep.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Effect2:
    e0: int
    ex: int
    ey: int
    ez: int


ZERO_E = Effect2(0, 0, 0, 0)
BASIS_0 = Effect2(1, 0, 0, 0)
BASIS_X = Effect2(0, 1, 0, 0)
BASIS_Y = Effect2(0, 0, 1, 0)
BASIS_Z = Effect2(0, 0, 0, 1)


def id_e(s: int) -> Effect2:
    return Effect2(2 * s, 0, 0, 0)


def add_e(a: Effect2, b: Effect2) -> Effect2:
    return Effect2(a.e0 + b.e0, a.ex + b.ex, a.ey + b.ey, a.ez + b.ez)


def smul_e(k: int, a: Effect2) -> Effect2:
    return Effect2(k * a.e0, k * a.ex, k * a.ey, k * a.ez)


def bloch_norm_sq(e: Effect2) -> int:
    return e.ex * e.ex + e.ey * e.ey + e.ez * e.ez


def is_psd(e: Effect2) -> bool:
    return e.e0 >= 0 and bloch_norm_sq(e) <= e.e0 * e.e0


def born_trace_num(rho: Effect2, e: Effect2) -> int:
    return rho.e0 * e.e0 + rho.ex * e.ex + rho.ey * e.ey + rho.ez * e.ez


def antipodal(e: Effect2) -> Effect2:
    return Effect2(e.e0, -e.ex, -e.ey, -e.ez)


def bell_sign(e: Effect2) -> int:
    if e.ez > 0:
        return 1
    if e.ez < 0:
        return 0
    if e.ex > 0:
        return 1
    if e.ex < 0:
        return 0
    if e.ey > 0:
        return 1
    return 0


def random_psd(rng: random.Random, max_r: int = 200) -> Effect2:
    ex = rng.randint(-max_r, max_r)
    ey = rng.randint(-max_r, max_r)
    ez = rng.randint(-max_r, max_r)
    min_e0 = math.isqrt(ex * ex + ey * ey + ez * ez)
    if min_e0 * min_e0 < ex * ex + ey * ey + ez * ez:
        min_e0 += 1
    e0 = min_e0 + rng.randint(0, 50)
    return Effect2(e0, ex, ey, ez)


def main() -> None:
    rng = random.Random(2027010110)
    n_trials = 500

    # Part A checks
    trace_zero_ok = 0
    trace_add_ok = 0
    trace_id_ok = 0
    lagrange_ok = 0
    psd_nonneg_ok = 0

    # Part B checks
    decomp_ok = 0
    busch_rep_ok = 0

    # Part C checks
    bell_antipodal_ok = 0

    for _ in range(n_trials):
        rho = random_psd(rng)
        a = random_psd(rng)
        b = random_psd(rng)
        s = rng.randint(-100, 100)

        if born_trace_num(rho, ZERO_E) == 0:
            trace_zero_ok += 1
        if born_trace_num(rho, add_e(a, b)) == born_trace_num(rho, a) + born_trace_num(rho, b):
            trace_add_ok += 1
        if born_trace_num(rho, id_e(s)) == 2 * s * rho.e0:
            trace_id_ok += 1

        lhs = (
            bloch_norm_sq(rho) * bloch_norm_sq(a)
            - (rho.ex * a.ex + rho.ey * a.ey + rho.ez * a.ez) ** 2
        )
        rhs = (
            (rho.ex * a.ey - rho.ey * a.ex) ** 2
            + (rho.ey * a.ez - rho.ez * a.ey) ** 2
            + (rho.ez * a.ex - rho.ex * a.ez) ** 2
        )
        if lhs == rhs and lhs >= 0:
            lagrange_ok += 1

        if born_trace_num(rho, a) >= 0:
            psd_nonneg_ok += 1

        # Part B: basis decomposition & representation
        rebuilt = add_e(
            add_e(smul_e(a.e0, BASIS_0), smul_e(a.ex, BASIS_X)),
            add_e(smul_e(a.ey, BASIS_Y), smul_e(a.ez, BASIS_Z)),
        )
        if rebuilt == a:
            decomp_ok += 1

        w = Effect2(
            rng.randint(-50, 50),
            rng.randint(-50, 50),
            rng.randint(-50, 50),
            rng.randint(-50, 50),
        )
        lin_val = (
            a.e0 * born_trace_num(w, BASIS_0)
            + a.ex * born_trace_num(w, BASIS_X)
            + a.ey * born_trace_num(w, BASIS_Y)
            + a.ez * born_trace_num(w, BASIS_Z)
        )
        if lin_val == born_trace_num(w, a):
            busch_rep_ok += 1

        # Part C: Bell 1966 antipodal check on random nonzero Bloch vector
        e = a
        if e.ex == 0 and e.ey == 0 and e.ez == 0:
            e = Effect2(1, 0, 0, 1)
        if bell_sign(e) + bell_sign(antipodal(e)) == 1:
            bell_antipodal_ok += 1

    # Trine POVM verification
    trine0 = Effect2(2, 0, 0, -2)
    trine1 = Effect2(2, 1, 0, 1)
    trine2 = Effect2(2, -1, 0, 1)
    trine_sum = add_e(add_e(trine0, trine1), trine2)
    trine_valid = is_psd(trine0) and is_psd(trine1) and is_psd(trine2) and (trine_sum == id_e(3))

    bell_trine_sum = bell_sign(trine0) + bell_sign(trine1) + bell_sign(trine2)
    bell_fails_trine = (bell_trine_sum == 2) and (bell_trine_sum != 1)

    # Check Born trace on the same trine POVM (for normalized rho with e0=1, scaled by 6 -> total=6)
    test_rho = Effect2(5, 3, 0, 4)  # normalized pure state (3/5, 0, 4/5)
    born_trine_sum = (
        born_trace_num(test_rho, trine0)
        + born_trace_num(test_rho, trine1)
        + born_trace_num(test_rho, trine2)
    )
    born_trine_normalized = born_trine_sum == 2 * 3 * test_rho.e0

    # Part D: Exact Nat uniqueness and continuous real-p residual sweep
    nat_unique_ok = all((3**p + 4**p == 5**p) == (p == 2) for p in range(0, 31))
    p_sweep = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0]
    sweep_residuals = {p: (3.0 / 5.0) ** p + (4.0 / 5.0) ** p - 1.0 for p in p_sweep}

    print("=== Q10 Born Rule Gap Bridge Test (Q10_BornRuleGap.lean) ===")
    print(f"Trials: {n_trials}")
    print(f"[A] trace_zero_ok: {trace_zero_ok}/{n_trials}")
    print(f"[A] trace_add_ok: {trace_add_ok}/{n_trials}")
    print(f"[A] trace_id_ok: {trace_id_ok}/{n_trials}")
    print(f"[A] lagrange_cs_ok: {lagrange_ok}/{n_trials}")
    print(f"[A] psd_nonneg_ok: {psd_nonneg_ok}/{n_trials}")
    print(f"[B] basis_decomp_ok: {decomp_ok}/{n_trials}")
    print(f"[B] busch_rep_ok: {busch_rep_ok}/{n_trials}")
    print(f"[C] bell_antipodal_ok: {bell_antipodal_ok}/{n_trials}")
    print(f"[C] trine_povm_valid: {trine_valid} (sum={trine_sum})")
    print(
        f"[C] NEGATIVE RESULT — bell_sign trine sum: {bell_trine_sum} (expected 1) -> "
        f"fails_trine={bell_fails_trine}"
    )
    print(
        f"[C] born_trace trine sum: {born_trine_sum} == {2 * 3 * test_rho.e0} -> "
        f"normalized={born_trine_normalized}"
    )
    print(f"[D] pyth_345_unique_p0_30: {nat_unique_ok}")
    print("[D] Continuous 3-4-5 p-norm residual ((3/5)^p + (4/5)^p - 1):")
    for p, res in sweep_residuals.items():
        status = "EXACT" if abs(res) < 1e-12 else "FAILS"
        print(f"    p={p:.1f}: residual={res:+.6f} [{status}]")

    all_pass = (
        trace_zero_ok == n_trials
        and trace_add_ok == n_trials
        and trace_id_ok == n_trials
        and lagrange_ok == n_trials
        and psd_nonneg_ok == n_trials
        and decomp_ok == n_trials
        and busch_rep_ok == n_trials
        and bell_antipodal_ok == n_trials
        and trine_valid
        and bell_fails_trine
        and born_trine_normalized
        and nat_unique_ok
        and abs(sweep_residuals[2.0]) < 1e-12
        and all(abs(sweep_residuals[p]) > 1e-3 for p in p_sweep if p != 2.0)
    )
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
