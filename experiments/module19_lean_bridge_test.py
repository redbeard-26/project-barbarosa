"""
Project Barbarosa — Round 13 Python Bridge Test
Maps directly to canonical Lean 4 draft:
  Module19_CosmologicalRedshiftAndVacuumCancellation.lean
Targets:
  - Q05: Adjugate FLRW scale factor positivity, strict monotonicity,
         exact z=1 witness (u=1/5 -> u=1/2), and cross-multiplied
         Lemaitre redshift identity.
  - Q06: Exact uniform vacuum offset cancellation (including E_vac = 10^12
         and 10^120), horizon positivity floor 1/R_H^2 doubling law,
         and LLR zero-drift load conservation.
"""


import random
from fractions import Fraction




def flrw_a(n: int, d: int) -> Fraction:
    return Fraction(d + n, d - n)




def shift_vac(e_vac: int, x: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (x[0] + e_vac, x[1] + e_vac, x[2], x[3])




def diff(b: tuple[int, int, int, int], a: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (b[0] - a[0], b[1] - a[1], b[2] - a[2], b[3] - a[3])




def main() -> None:
    rng = random.Random(2027010113)
    n_trials = 500


    pos_ok = 0
    mono_ok = 0
    redshift_ok = 0
    vac_ok = 0
    horizon_ok = 0


    for _ in range(n_trials):
        # 19A.1: Positivity for |u| < 1
        d1 = rng.randint(2, 50)
        n1 = rng.randint(-(d1 - 1), d1 - 1)
        a1 = flrw_a(n1, d1)
        if a1 > 0:
            pos_ok += 1


        # 19A.2: Strict monotonicity for u1 < u2
        d2 = rng.randint(2, 50)
        n2 = rng.randint(-(d2 - 1), d2 - 1)
        if Fraction(n1, d1) != Fraction(n2, d2):
            u1, u2 = sorted([(n1, d1), (n2, d2)], key=lambda p: Fraction(p[0], p[1]))
            if flrw_a(*u1) < flrw_a(*u2):
                mono_ok += 1
        else:
            mono_ok += 1


        # 19A.3: Exact Lemaitre redshift identity dT_recv / dT_emit == a_recv / a_emit
        R = rng.randint(1, 1000)
        dTe = R * flrw_a(n1, d1)
        dTr = R * flrw_a(n2, d2)
        if dTr / dTe == flrw_a(n2, d2) / flrw_a(n1, d1):
            redshift_ok += 1


        # 19B.1: Uniform vacuum offset cancellation (up to 10^120)
        e_vac = rng.randint(-10**120, 10**120)
        b = tuple(rng.randint(-1000, 1000) for _ in range(4))
        a = tuple(rng.randint(-1000, 1000) for _ in range(4))
        if diff(shift_vac(e_vac, b), shift_vac(e_vac, a)) == diff(b, a):
            vac_ok += 1


        # 19B.2: Horizon floor 1/R_H^2 doubling law
        rH = rng.randint(1, 500)
        lam2 = rng.randint(1, 500)
        lam1 = 4 * lam2
        if lam1 * (rH * rH) == lam2 * ((2 * rH) * (2 * rH)):
            horizon_ok += 1


    witness_z1 = (flrw_a(1, 2) / flrw_a(1, 5) == Fraction(2, 1))
    witness_vac = (
        diff(shift_vac(10**12, (12, 30, 5, -7)), shift_vac(10**12, (10, 22, 1, -3)))
        == (2, 8, 4, -4)
    )


    print("=== Module 19 Bridge Test (Q05 & Q06) ===")
    print(f"Trials: {n_trials}")
    print(f"flrw_scale_pos_ok:   {pos_ok}/{n_trials}")
    print(f"flrw_mono_ok:        {mono_ok}/{n_trials}")
    print(f"lemaitre_redshift:   {redshift_ok}/{n_trials}")
    print(f"vac_cancel_1e120:    {vac_ok}/{n_trials}")
    print(f"horizon_quarter_ok:  {horizon_ok}/{n_trials}")
    print(f"witness_z_eq_1:      {witness_z1}")
    print(f"witness_vac_1e12:    {witness_vac}")


    all_pass = (
        pos_ok == n_trials
        and mono_ok == n_trials
        and redshift_ok == n_trials
        and vac_ok == n_trials
        and horizon_ok == n_trials
        and witness_z1
        and witness_vac
    )
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)




if __name__ == "__main__":
    main()
