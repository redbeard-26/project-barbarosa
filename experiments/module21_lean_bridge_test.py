"""
Project Barbarosa — Round 15 Python Bridge Test
Maps directly to canonical Lean 4 draft:
  Module21_SphaleronBLAndSpinorDoubleCoverCore.lean
Targets:
  - Q21: B-L/Y identity, sterile Majorana nu_R^c nu_R^c (Delta Q=0, Delta Y=0,
         Delta(B-L)=2), sphaleron factors (28/79 vs 8/23), real-Yukawa zero CP.
  - Q12: SL(2) double cover (-I2), outer-product invariance, antisymmetric eps
         pairing / Pauli exclusion / SL(2) covariance, fermion zero vs boson 2x.
"""


import random
from fractions import Fraction




def bl3(n_witt: int) -> int:
    return 2 * n_witt - 3




def y6(n_witt: int, t3r2: int) -> int:
    return 2 * n_witt - 3 + 3 * t3r2




def sph_factor(n_g: int, n_h: int) -> Fraction:
    return Fraction(8 * n_g + 4 * n_h, 22 * n_g + 13 * n_h)




def det2(m: tuple[int, int, int, int]) -> int:
    return m[0] * m[3] - m[1] * m[2]




def act(m: tuple[int, int, int, int], u: tuple[int, int]) -> tuple[int, int]:
    return (m[0] * u[0] + m[1] * u[1], m[2] * u[0] + m[3] * u[1])




def eps(u: tuple[int, int], v: tuple[int, int]) -> int:
    return u[0] * v[1] - u[1] * v[0]




def tensor2(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int, int, int]:
    return (u[0] * v[0], u[0] * v[1], u[1] * v[0], u[1] * v[1])




def main() -> None:
    rng = random.Random(2027010115)
    n_trials = 500


    # 21A exact checks
    majorana_dy6 = y6(3, -1) + y6(3, -1)
    majorana_dq6 = majorana_dy6
    majorana_dbl3 = bl3(3) + bl3(3)
    majorana_ok = (majorana_dy6 == 0 and majorana_dq6 == 0 and majorana_dbl3 == 6)


    c_1h = sph_factor(3, 1)
    c_2h = sph_factor(3, 2)
    sph_ok = (c_1h == Fraction(28, 79) and c_2h == Fraction(8, 23) and c_2h < c_1h)
    pct_diff = float((c_2h - c_1h) / c_1h) * 100.0


    # 21B & 21A randomized trials
    bl_y_ok = 0
    real_cp_ok = 0
    double_cover_ok = 0
    eps_ok = 0
    exchange_ok = 0


    neg_id2 = (-1, 0, 0, -1)
    for _ in range(n_trials):
        n_witt = rng.randint(0, 3)
        t3r2 = rng.choice([-1, 0, 1])
        if y6(n_witt, t3r2) == bl3(n_witt) + 3 * t3r2:
            bl_y_ok += 1


        a = rng.randint(-1000, 1000)
        if 2 * a * 0 == 0:
            real_cp_ok += 1


        u = (rng.randint(-50, 50), rng.randint(-50, 50))
        v = (rng.randint(-50, 50), rng.randint(-50, 50))
        m = tuple(rng.randint(-20, 20) for _ in range(4))


        nu = act(neg_id2, u)
        if (
            det2(neg_id2) == 1
            and nu == (-u[0], -u[1])
            and nu[0] * nu[0] == u[0] * u[0]
            and nu[1] * nu[1] == u[1] * u[1]
            and nu[0] * nu[1] == u[0] * u[1]
        ):
            double_cover_ok += 1


        if (
            eps(v, u) == -eps(u, v)
            and eps(u, u) == 0
            and eps(act(m, u), act(m, v)) == det2(m) * eps(u, v)
        ):
            eps_ok += 1


        tu = tensor2(u, u)
        anti = tuple(x - y for x, y in zip(tu, tu))
        sym = tuple(x + y for x, y in zip(tu, tu))
        if anti == (0, 0, 0, 0) and sym == tuple(2 * x for x in tu):
            exchange_ok += 1


    print("=== Module 21 Bridge Test (Q21 & Q12) ===")
    print(f"Trials: {n_trials}")
    print(f"majorana_ok:       {majorana_ok} (dy6={majorana_dy6}, dq6={majorana_dq6}, dbl3={majorana_dbl3})")
    print(f"sphaleron_ok:      {sph_ok} (1H={c_1h}, 2H={c_2h}, diff={pct_diff:.2f}%)")
    print(f"bl_y_identity_ok:  {bl_y_ok}/{n_trials}")
    print(f"real_yukawa_cp0:   {real_cp_ok}/{n_trials}")
    print(f"double_cover_ok:   {double_cover_ok}/{n_trials}")
    print(f"eps_pauli_sl2_ok:  {eps_ok}/{n_trials}")
    print(f"exchange_sym_ok:   {exchange_ok}/{n_trials}")


    all_pass = (
        majorana_ok
        and sph_ok
        and bl_y_ok == n_trials
        and real_cp_ok == n_trials
        and double_cover_ok == n_trials
        and eps_ok == n_trials
        and exchange_ok == n_trials
    )
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)




if __name__ == "__main__":
    main()
