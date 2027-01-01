#!/usr/bin/env python3
"""
Companion Python bridge test for Project Barbarosa Q03 proposal:
  formal/proposals/2027-01-01/Q03_GravityDefectGap.lean

Verifies every exact integer algebraic identity & bound in Q03_GravityDefectGap.lean
across 1,000 randomized trials (seed 2027010103), AND reports honest negative
results for weak curvature defects masked by finite-precision link/clock noise.

Usage:
    python3 experiments/q03_lean_bridge_test.py
"""

from __future__ import annotations
import math
import random


def tri_defect(a: int, b: int, c: int) -> int:
    return c - (a + b)


def is_flat(a: int, b: int, c: int) -> bool:
    return a + b >= c


def two_way_echo(t_emit: int, t_bounce: int, t_recv: int) -> int:
    return (t_bounce - t_emit) + (t_recv - t_bounce)


def sym_action(L: int, x: int) -> int:
    return x * x + (L - x) * (L - x)


def biased_action(L: int, alpha: int, x: int) -> int:
    return x * x + (L - x) * (L - x) - 2 * alpha * x


def main() -> int:
    rng = random.Random(2027010103)
    trials = 1000

    # --- Part A: Triangle defect noise bounds ---
    a1_ok = 0
    a2_ok = 0
    a2_triggered = 0
    a3_masked_ok = 0
    a3_cases = 0
    a4_margin_ok = 0
    a4_cases = 0

    for _ in range(trials):
        a = rng.randint(1, 500)
        b = rng.randint(1, 500)
        c = rng.randint(1, 1200)
        eps = rng.randint(0, 40)

        da = rng.randint(-eps, eps)
        db = rng.randint(-eps, eps)
        dc = rng.randint(-eps, eps)
        a_p, b_p, c_p = a + da, b + db, c + dc

        d_true = tri_defect(a, b, c)
        d_meas = tri_defect(a_p, b_p, c_p)

        # Theorem A1: Lipschitz 3*eps bound
        if d_true - 3 * eps <= d_meas <= d_true + 3 * eps:
            a1_ok += 1

        # Theorem A2: Detected defect > 3*eps forbids flat patch
        if d_meas > 3 * eps:
            a2_triggered += 1
            if not is_flat(a, b, c):
                a2_ok += 1

        # Theorem A3: Weak positive defect (0 < d_true <= 3*eps) can be masked
        if 0 < d_true <= 3 * eps:
            a3_cases += 1
            if is_flat(a + eps, b + eps, c - eps):
                a3_masked_ok += 1

        # Theorem A4: Margin k >= 1 ensures survival
        k = rng.randint(1, 5)
        if d_true > 3 * k * eps:
            a4_cases += 1
            if d_meas > 3 * (k - 1) * eps and d_meas > 0:
                a4_margin_ok += 1

    # --- Concrete Witnesses A5 & A6 ---
    w_a5 = (
        tri_defect(4, 4, 10) == 2
        and tri_defect(4, 4, 10) <= 3 * 1
        and is_flat(5, 5, 9)
    )
    w_a6 = (
        tri_defect(4, 4, 12) == 4
        and 3 * 1 < tri_defect(4, 4, 12)
        and all(
            not is_flat(ap, bp, cp)
            for ap in range(3, 6)
            for bp in range(3, 6)
            for cp in range(11, 14)
        )
    )

    # --- Part B: Clock zero-point shift cancellation ---
    b1_max_err = 0
    for _ in range(trials):
        te = rng.randint(-10_000, 10_000)
        tb = te + rng.randint(0, 5_000)
        tr = tb + rng.randint(0, 5_000)
        dA = rng.randint(-100_000, 100_000)
        dB = rng.randint(-100_000, 100_000)
        err = abs(two_way_echo(te + dA, tb + dB, tr + dA) - two_way_echo(te, tb, tr))
        if err > b1_max_err:
            b1_max_err = err

    # --- Part C: Discrete action identities ---
    c1_ok = 0
    c2_ok = 0
    for _ in range(trials):
        L = rng.randint(0, 200)
        alpha = rng.randint(-100, 100)
        x = rng.randint(-200, 200)
        if 2 * sym_action(L, x) == L * L + (2 * x - L) * (2 * x - L):
            c1_ok += 1
        lhs = 2 * biased_action(L, alpha, x)
        rhs = (2 * x - (L + alpha)) ** 2 + (L * L - 2 * alpha * L - alpha * alpha)
        if lhs == rhs:
            c2_ok += 1

    w_c3 = biased_action(10, 2, 6) == 28 and biased_action(10, 2, 5) == 30

    # --- Honest Negative Result Stress Test: Realistic Weak-Field Precision Sweeps ---
    sweep_L = 1000.0
    sweep_results = []
    for true_delta in (1.0, 3.0, 10.0, 30.0):
        for eps_f in (0.5, 1.0, 2.0, 5.0):
            fn_count = 0
            fp_unthresholded = 0
            fp_thresholded = 0
            n_mc = 2000
            a0, b0 = sweep_L / 2.0, sweep_L / 2.0
            c0_curved = sweep_L + true_delta
            c0_flat = sweep_L
            for _ in range(n_mc):
                da = rng.uniform(-eps_f, eps_f)
                db = rng.uniform(-eps_f, eps_f)
                dc = rng.uniform(-eps_f, eps_f)
                d_curved_meas = (c0_curved + dc) - ((a0 + da) + (b0 + db))
                d_flat_meas = (c0_flat + dc) - ((a0 + da) + (b0 + db))
                if d_curved_meas <= 0.0:
                    fn_count += 1
                if d_flat_meas > 0.0:
                    fp_unthresholded += 1
                if d_flat_meas > 3.0 * eps_f:
                    fp_thresholded += 1
            snr = true_delta / (3.0 * eps_f)
            sweep_results.append(
                (true_delta, eps_f, snr, fn_count / n_mc, fp_unthresholded / n_mc, fp_thresholded / n_mc)
            )

    print("=== Q03 GravityDefectGap Lean Bridge Test (1000 trials, seed=2027010103) ===")
    print(f"[A1] defect_noise_bound:                 {a1_ok}/{trials}")
    print(f"[A2] detected_defect_forbids_flat_patch: {a2_ok}/{a2_triggered} (triggered)")
    print(f"[A3] weak_defect_masked_by_noise:        {a3_masked_ok}/{a3_cases} (weak cases)")
    print(f"[A4] margin_guarantees_survival:         {a4_margin_ok}/{a4_cases} (margin cases)")
    print(f"[A5] witness_4_4_10_masked_at_eps1:      {w_a5}")
    print(f"[A6] witness_4_4_12_survives_eps1:       {w_a6}")
    print(f"[B1] clock_shift_max_err:                {b1_max_err}")
    print(f"[C1] sym_action_completion_of_square:    {c1_ok}/{trials}")
    print(f"[C2] biased_action_shifts_equilibrium:   {c2_ok}/{trials}")
    print(f"[C3] witness_L10_a2_28_vs_30:            {w_c3}")

    print("\n=== Honest Negative-Result Sweep: Weak Defect vs. Uniform Link Noise ε ===")
    print(f"{'Δ_true':>7} {'ε':>5} {'Δ/(3ε)':>7} {'FN(Δ<=0)':>10} {'FP(Δ>0)':>10} {'FP(Δ>3ε)':>11}")
    for true_delta, eps_f, snr, fn_r, fp_raw, fp_thr in sweep_results:
        print(
            f"{true_delta:7.1f} {eps_f:5.1f} {snr:7.2f} {fn_r:10.3f} {fp_raw:10.3f} {fp_thr:11.3f}"
        )

    all_pass = (
        a1_ok == trials
        and a2_ok == a2_triggered
        and a3_masked_ok == a3_cases
        and a4_margin_ok == a4_cases
        and w_a5
        and w_a6
        and b1_max_err == 0
        and c1_ok == trials
        and c2_ok == trials
        and w_c3
        and all(fp_thr == 0.0 for *_, fp_thr in sweep_results)
    )
    print(f"\nALL THEOREM BRIDGE ASSERTIONS PASS: {all_pass}")
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
