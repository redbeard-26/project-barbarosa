"""
Project Barbarosa — Round 14 Python Bridge Test
Maps directly to canonical Lean 4 draft:
  Module20_LoopHolonomyAndRCHOAnomaliesCore.lean
Targets:
  - Q13: Two-party U(1) phase cancellation, 3-party loop holonomy gauge
         invariance, loop reversal, and bilinear Lorentz sign rule.
  - Q18 / Q17: Scaled-by-6 exact integer 32_C quantum numbers, charge
               quantization, all 4 chiral anomalies, bare sin^2(theta_W)=3/8,
               and Z_3 color-triality hypercharge lock.
"""


import random
from fractions import Fraction




def y6(m: tuple[int, int, int, int, int, int]) -> int:
    _, n_witt, _, t3r2, _, _ = m
    return 2 * n_witt - 3 + 3 * t3r2




def q6(m: tuple[int, int, int, int, int, int]) -> int:
    _, _, t3l2, _, _, _ = m
    return 3 * t3l2 + y6(m)




ONE_GEN = [
    (1, 0,  1,  0, 3, 0),  # nu_L
    (1, 0, -1,  0, 3, 0),  # e_L
    (3, 1,  0, -1, 0, 4),  # u_R^c
    (3, 1,  0,  1, 0, 4),  # d_R^c
    (3, 2,  1,  0, 3, 4),  # u_L
    (3, 2, -1,  0, 3, 4),  # d_L
    (1, 3,  0, -1, 0, 0),  # nu_R^c
    (1, 3,  0,  1, 0, 0),  # e_R^c
]




def main() -> None:
    rng = random.Random(2027010114)
    n_trials = 500


    echo_ok = 0
    holonomy_ok = 0
    reversal_ok = 0
    lorentz_ok = 0


    for _ in range(n_trials):
        pAB, pBC, pCA = (rng.randint(-10_000, 10_000) for _ in range(3))
        tA, tB, tC = (rng.randint(-10_000, 10_000) for _ in range(3))
        q = rng.randint(-10, 10)


        if pAB + (-pAB) == 0:
            echo_ok += 1


        orig = pAB + pBC + pCA
        shifted = (pAB + (tB - tA)) + (pBC + (tC - tB)) + (pCA + (tA - tC))
        if shifted == orig:
            holonomy_ok += 1


        if (-pCA) + (-pBC) + (-pAB) == -orig:
            reversal_ok += 1


        if (
            0 * orig == 0
            and (-q) * orig == -(q * orig)
            and q * (-orig) == -(q * orig)
            and (-q) * (-orig) == q * orig
        ):
            lorentz_ok += 1


    # 20B exact integer RCHO checks
    weyl_count = sum(m[0] for m in ONE_GEN)
    allowed_q6 = {0, -6, 6, 4, -4, -2, 2}
    charge_quant_ok = all(q6(m) in allowed_q6 for m in ONE_GEN)


    anom_y = sum(m[0] * y6(m) for m in ONE_GEN)
    anom_y3 = sum(m[0] * (y6(m) ** 3) for m in ONE_GEN)
    anom_c2l_y = sum(m[0] * m[4] * y6(m) for m in ONE_GEN)
    anom_c2c_y = sum(m[0] * m[5] * y6(m) for m in ONE_GEN)
    anomalies_ok = (anom_y == 0 and anom_y3 == 0 and anom_c2l_y == 0 and anom_c2c_y == 0)


    tr_t3l6 = sum(m[0] * (3 * m[2]) ** 2 for m in ONE_GEN)
    tr_y6 = sum(m[0] * (y6(m) ** 2) for m in ONE_GEN)
    tr_q6 = sum(m[0] * (q6(m) ** 2) for m in ONE_GEN)
    sin2_w = Fraction(tr_t3l6, tr_q6)
    weinberg_ok = (tr_t3l6 == 72 and tr_y6 == 120 and tr_q6 == 192 and sin2_w == Fraction(3, 8))


    triality_ok = all(
        (m[0] == 3 and y6(m) % 3 != 0) or (m[0] == 1 and y6(m) % 3 == 0)
        for m in ONE_GEN
    )


    print("=== Module 20 Bridge Test (Q13, Q18 & Q17) ===")
    print(f"Trials: {n_trials}")
    print(f"two_party_echo_ok:   {echo_ok}/{n_trials}")
    print(f"holonomy_gauge_ok:   {holonomy_ok}/{n_trials}")
    print(f"holonomy_rev_ok:     {reversal_ok}/{n_trials}")
    print(f"lorentz_sign_ok:     {lorentz_ok}/{n_trials}")
    print(f"weyl_count:          {weyl_count}")
    print(f"charge_quant_ok:     {charge_quant_ok}")
    print(f"anomalies_zero:      ({anom_y}, {anom_y3}, {anom_c2l_y}, {anom_c2c_y}) -> {anomalies_ok}")
    print(f"weinberg_traces:     trT3L6={tr_t3l6}, trY6={tr_y6}, trQ6={tr_q6}, sin2_W={sin2_w}")
    print(f"triality_lock_ok:    {triality_ok}")


    all_pass = (
        echo_ok == n_trials
        and holonomy_ok == n_trials
        and reversal_ok == n_trials
        and lorentz_ok == n_trials
        and weyl_count == 16
        and charge_quant_ok
        and anomalies_ok
        and weinberg_ok
        and triality_ok
    )
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)




if __name__ == "__main__":
    main()
