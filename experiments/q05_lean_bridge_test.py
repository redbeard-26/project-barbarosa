"""
Project Barbarosa — Q05 Companion Bridge Test (2027-01-01)

Maps directly to pure Lean 4 core proposal:
  formal/proposals/2027-01-01/Q05_CosmologicalRedshiftGap.lean

Targets:
  1. Guarded FLRW scale-factor monotonicity + negative-denominator counterexample
     (closes the Round 12-13 audit gap in Module 19).
  2. Discrete Hubble law: expanding link lengths vs. growing link counts,
     exact fractional duality, and small-N integer quantization drift
     (reported honestly as a negative result for naive integer rounding).
  3. Etherington distance-duality / luminosity-distance relation:
     d_L = (1+z) d_M = (1+z)^2 d_A, plus quantitative FLRW vs. tired-light
     discrepancy across redshifts z in [0.1, 2.0].
"""

import math
import random
from fractions import Fraction


def flrw_num(n: int, d: int) -> int:
    return d + n


def flrw_den(n: int, d: int) -> int:
    return d - n


def flrw_scale(n: int, d: int) -> Fraction:
    return Fraction(flrw_num(n, d), flrw_den(n, d))


def main() -> None:
    rng = random.Random(2027010105)
    n_trials = 500

    # --- 1. Guarded FLRW monotonicity + unguarded counterexample ---
    guarded_ok = 0
    for _ in range(n_trials):
        d1 = rng.randint(2, 60)
        n1 = rng.randint(-(d1 - 1), d1 - 1)
        d2 = rng.randint(2, 60)
        n2 = rng.randint(-(d2 - 1), d2 - 1)
        if n1 * d2 < n2 * d1:
            u1, d_u1, u2, d_u2 = n1, d1, n2, d2
        elif n2 * d1 < n1 * d2:
            u1, d_u1, u2, d_u2 = n2, d2, n1, d1
        else:
            guarded_ok += 1
            continue
        lhs = flrw_num(u1, d_u1) * flrw_den(u2, d_u2)
        rhs = flrw_num(u2, d_u2) * flrw_den(u1, d_u1)
        if (flrw_den(u1, d_u1) > 0) and (flrw_den(u2, d_u2) > 0) and (lhs < rhs):
            guarded_ok += 1

    # Negative-denominator counterexample: u1 = 1/(-2) = -0.5 < u2 = 1/2 = +0.5
    counter_cross_reversed = (1 * (-2) < 1 * 2)
    counter_scale_reversed = (
        flrw_num(1, 2) * flrw_den(1, -2) < flrw_num(1, -2) * flrw_den(1, 2)
    )
    counter_ok = counter_cross_reversed and counter_scale_reversed

    # --- 2. Discrete Hubble law: expanding link lengths vs. growing link counts ---
    hubble_len_ok = 0
    hubble_cnt_ok = 0
    hubble_dual_ok = 0
    for _ in range(n_trials):
        N = rng.randint(1, 500)
        ell = rng.randint(1, 500)
        dell = rng.randint(1, 50)
        # Expanding lengths
        d0 = N * ell
        d1_len = N * (ell + dell)
        v_len = d1_len - d0
        if v_len == N * dell and v_len * ell == d0 * dell:
            hubble_len_ok += 1
        # Growing counts with exact matching fraction (dN = k * N, dell = k * ell)
        k = rng.randint(1, 10)
        dN_exact = k * N
        dell_exact = k * ell
        v_len_exact = N * (ell + dell_exact) - N * ell
        v_cnt_exact = (N + dN_exact) * ell - N * ell
        if v_cnt_exact == dN_exact * ell and v_cnt_exact * N == d0 * dN_exact:
            hubble_cnt_ok += 1
        if v_len_exact == v_cnt_exact:
            hubble_dual_ok += 1

    # Negative result: integer link-count rounding causes Hubble sawtooth error
    quant_witness_ok = (4 * 2 < 3 * 3) and (3 * 3 < 5 * 2)
    small_n_max_rel_err = 0.0
    large_n_max_rel_err = 0.0
    target_ratio = Fraction(3, 2)  # exact scale factor a = 1.5
    for N0 in range(3, 21):
        exact_N1 = target_ratio * N0
        rounded_N1 = round(float(exact_N1))
        rel_err = abs(rounded_N1 - float(exact_N1)) / float(exact_N1)
        small_n_max_rel_err = max(small_n_max_rel_err, rel_err)
    for N0 in range(1000, 1021):
        exact_N1 = target_ratio * N0
        rounded_N1 = round(float(exact_N1))
        rel_err = abs(rounded_N1 - float(exact_N1)) / float(exact_N1)
        large_n_max_rel_err = max(large_n_max_rel_err, rel_err)

    # --- 3. Etherington luminosity-distance & FLRW vs. tired-light ---
    etherington_ok = 0
    tl_sep_ok = 0
    for _ in range(n_trials):
        z_den = rng.randint(1, 100)
        z_num = z_den + rng.randint(1, 200)  # expanding epoch: z > 0
        dA = Fraction(rng.randint(1, 500), rng.randint(1, 50))
        one_plus_z = Fraction(z_num, z_den)
        dM = one_plus_z * dA
        dL = one_plus_z * dM
        # Exact cross-multiplied identity: dL * z_den^2 == dA * z_num^2
        if dL * (z_den * z_den) == dA * (z_num * z_num):
            etherington_ok += 1
        # Separation: FLRW dL^2 / dM^2 = (1+z)^2 > (1+z) = tired-light
        if (dL * dL) > (one_plus_z * dM * dM):
            tl_sep_ok += 1

    # Concrete redshift table comparing FLRW vs. tired-light luminosity distance
    z_table = []
    for z_val in (0.1, 0.5, 1.0, 2.0):
        flrw_factor = 1.0 + z_val
        tl_factor = math.sqrt(1.0 + z_val)
        flux_ratio = (flrw_factor / tl_factor) ** 2  # = 1 + z
        z_table.append((z_val, flrw_factor, tl_factor, flux_ratio))

    print("=== Q05 Cosmological Redshift Gap Bridge Test ===")
    print(f"Trials per randomized check: {n_trials} (seed=2027010105)")
    print(f"guarded_flrw_monotonicity: {guarded_ok}/{n_trials}")
    print(f"unguarded_denom_counterexample: {counter_ok}")
    print(f"hubble_expanding_lengths: {hubble_len_ok}/{n_trials}")
    print(f"hubble_growing_counts: {hubble_cnt_ok}/{n_trials}")
    print(f"hubble_duality_exact: {hubble_dual_ok}/{n_trials}")
    print(f"quantization_witness_N3_a1.5: {quant_witness_ok}")
    print(
        f"NEGATIVE RESULT (integer rounding drift at a=1.5): "
        f"small N (3..20) max rel err = {small_n_max_rel_err:.4%}, "
        f"large N (1000..1020) max rel err = {large_n_max_rel_err:.4%}"
    )
    print(f"etherington_distance_duality: {etherington_ok}/{n_trials}")
    print(f"flrw_gt_tired_light: {tl_sep_ok}/{n_trials}")
    print("FLRW vs. tired-light d_L/d_M & flux dimming factor:")
    for z_val, ff, tf, fr in z_table:
        print(
            f"  z={z_val:.1f}: FLRW d_L/d_M={ff:.3f}, "
            f"tired-light d_L/d_M={tf:.3f}, FLRW/TL flux-dimming={fr:.2f}x"
        )

    all_pass = (
        guarded_ok == n_trials
        and counter_ok
        and hubble_len_ok == n_trials
        and hubble_cnt_ok == n_trials
        and hubble_dual_ok == n_trials
        and quant_witness_ok
        and etherington_ok == n_trials
        and tl_sep_ok == n_trials
    )
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
