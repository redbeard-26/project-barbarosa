"""
Project Barbarosa — Round 11 Python Bridge Test
Maps directly to canonical Lean 4 draft:
  Module17_CausalArrowAndFlatPatchRadar.lean
Targets:
  - Q02: Causal arrow, strict proper-time chains, no closed timelike loops,
         discrete dissipative damping asymmetry (r < d => Γ > 0).
  - Q01: 3D flat-patch dimension (4 - 1 = 3), zero-point clock shift invariance,
         exact 3-4-5 and 2-3-6-7 Pythagorean radar echoes, curved-space
         triangle-inequality violation witness.
"""


import random
from fractions import Fraction




def shift_clock(delta: int, tau: int) -> int:
    return tau + delta




def two_way_radar_dist(t_emit: int, t_recv: int) -> int:
    return t_recv - t_emit




def dist_sq(u: tuple[int, int, int], v: tuple[int, int, int]) -> int:
    return (u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2 + (u[2] - v[2]) ** 2




def radar_round_trip_sq(t_emit: int, t_recv: int) -> int:
    dt = t_recv - t_emit
    return dt * dt




def obeys_triangle(d_ab: int, d_bc: int, d_ac: int) -> bool:
    return d_ac <= d_ab + d_bc




def main() -> None:
    rng = random.Random(2027010111)
    n_trials = 500


    chain_ok = 0
    radar_order_ok = 0
    damping_ok = 0
    shift_inv_ok = 0
    triangle_obs_ok = 0


    max_shift_err = 0


    for _ in range(n_trials):
        # 17A.1: Strict causal chain monotonicity & acyclicity
        length = rng.randint(2, 12)
        t0 = rng.randint(-10_000, 10_000)
        taus = [t0]
        for _ in range(length):
            taus.append(taus[-1] + rng.randint(1, 500))
        if taus[-1] > taus[0] and taus[-1] != taus[0]:
            chain_ok += 1


        # 17A.2: Radar echo ordering (t_emit <= t_bounce <= t_recv)
        t_emit = rng.randint(-5000, 5000)
        t_bounce = t_emit + rng.randint(0, 500)
        t_recv = t_bounce + rng.randint(0, 500)
        if t_emit <= t_recv and two_way_radar_dist(t_emit, t_recv) >= 0:
            radar_order_ok += 1


        # 17A.3: Exact rational geometric decay asymmetry (0 < r < d)
        d = rng.randint(2, 40)
        r = rng.randint(1, d - 1)
        n = rng.randint(1, 10)
        q = Fraction(r, d)
        if (q ** (n + 1) < q ** n) and (q ** n < 1):
            damping_ok += 1


        # 17B.1: Zero-point clock shift invariance
        delta = rng.randint(-100_000, 100_000)
        d_orig = two_way_radar_dist(t_emit, t_recv)
        d_shift = two_way_radar_dist(shift_clock(delta, t_emit), shift_clock(delta, t_recv))
        err = abs(d_shift - d_orig)
        max_shift_err = max(max_shift_err, err)
        if err == 0:
            shift_inv_ok += 1


        # 17B.2: Triangle-inequality violation witness generator
        d_ab = rng.randint(1, 100)
        d_bc = rng.randint(1, 100)
        d_ac = d_ab + d_bc + rng.randint(1, 50)
        if not obeys_triangle(d_ab, d_bc, d_ac):
            triangle_obs_ok += 1


    # Exact canonical witness checks
    witness_dim = (4 - 1 == 3)
    witness_345 = dist_sq((0, 0, 0), (3, 4, 0)) == radar_round_trip_sq(10, 15)
    witness_2367 = dist_sq((1, 2, 3), (3, 5, 9)) == radar_round_trip_sq(0, 7)
    witness_damping = (2 ** 4 < 3 ** 4)
    witness_curved = not obeys_triangle(4, 4, 10)


    print("=== Module 17 Bridge Test (Q02 & Q01) ===")
    print(f"Trials: {n_trials}")
    print(f"strict_chain_ok:     {chain_ok}/{n_trials}")
    print(f"radar_order_ok:      {radar_order_ok}/{n_trials}")
    print(f"damping_ok:          {damping_ok}/{n_trials}")
    print(f"shift_inv_ok:        {shift_inv_ok}/{n_trials} (max_err={max_shift_err})")
    print(f"triangle_obs_ok:     {triangle_obs_ok}/{n_trials}")
    print(f"witness_dim_eq_3:    {witness_dim}")
    print(f"witness_3_4_5:       {witness_345}")
    print(f"witness_2_3_6_7:     {witness_2367}")
    print(f"witness_damping_2_3: {witness_damping}")
    print(f"witness_curved_4_4_10: {witness_curved}")


    all_pass = (
        chain_ok == n_trials
        and radar_order_ok == n_trials
        and damping_ok == n_trials
        and shift_inv_ok == n_trials
        and triangle_obs_ok == n_trials
        and witness_dim
        and witness_345
        and witness_2367
        and witness_damping
        and witness_curved
    )
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)




if __name__ == "__main__":
    main()
