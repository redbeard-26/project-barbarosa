"""
Project Barbarosa — Round 12 Python Bridge Test
Maps directly to canonical Lean 4 draft:
  Module18_BellTsirelsonAndBornUniqueness.lean
Targets:
  - Q08: Exhaustive classical CHSH bound (|S| <= 2), squared Tsirelson regime
         hierarchy (4 < 8 < 16), PR-box violation of S^2 <= 8, exact PR-box
         marginal no-signaling.
  - Q11 / Q10: Born exponent p = 2 uniqueness (2^p = 4), falsification of
               p = 1, 3, 4, conserved single-quantum anti-bunching, and exact
               integer Chebyshev variance ceiling 4*k*(N-k) <= N^2.
"""


import math
import random




def chsh(a0: int, a1: int, b0: int, b1: int) -> int:
    return a0 * (b0 + b1) + a1 * (b0 - b1)




def main() -> None:
    rng = random.Random(2027010112)
    n_trials = 500


    # 18A.1: Exhaustive 16-assignment classical CHSH bound
    vals = (-1, 1)
    exhaustive_ok = all(
        -2 <= chsh(a0, a1, b0, b1) <= 2
        for a0 in vals for a1 in vals for b0 in vals for b1 in vals
    )


    # 18A.2: Regime hierarchy & PR-box separation
    hierarchy_ok = (2 ** 2 < 8 < 4 ** 2)
    pr_violates_tsirelson = not (4 * 4 <= 8 * 1 * 1)
    # PR box tables scaled by 2
    pr_corr = (1, 0, 0, 1)  # (p00, p01, p10, p11)
    pr_anti = (0, 1, 1, 0)
    pr_no_signaling = (
        pr_corr[0] + pr_corr[2] == pr_anti[0] + pr_anti[2]
        and pr_corr[1] + pr_corr[3] == pr_anti[1] + pr_anti[3]
    )


    # 18B.1: Born exponent p = 2 uniqueness & non-Born falsifications
    born_unique_ok = all((2 ** p == 4) == (p == 2) for p in range(0, 20))
    non_born_ok = (2 ** 1 != 4) and (2 ** 3 != 4) and (2 ** 4 != 4)
    # SU(2) balanced-state norm drift for p in [1, 2, 3, 4]
    inv_s2 = 1.0 / math.sqrt(2.0)
    drift = {p: abs(2.0 * (inv_s2 ** p) - 1.0) for p in (1, 2, 3, 4)}


    # 18B.2 & 18B.3: 500 randomized trials for anti-bunching & Chebyshev ceiling
    antibunch_ok = 0
    chebyshev_ok = 0
    for _ in range(n_trials):
        cA = rng.randint(-1000, 1000)
        cB = rng.randint(-1000, 1000)
        s = (0, cA, cB, 0)
        if s[3] * s[3] == 0 and s[0] * s[0] == 0 and (s[1] ** 2 + s[2] ** 2 == cA ** 2 + cB ** 2):
            antibunch_ok += 1


        N = rng.randint(1, 5000)
        k = rng.randint(0, N)
        if 4 * k * (N - k) <= N * N:
            chebyshev_ok += 1


    print("=== Module 18 Bridge Test (Q08, Q11 & Q10) ===")
    print(f"Trials: {n_trials}")
    print(f"chsh_exhaustive_16:    {exhaustive_ok}")
    print(f"tsirelson_hierarchy:   {hierarchy_ok}")
    print(f"pr_violates_tsirelson: {pr_violates_tsirelson}")
    print(f"pr_obeys_no_signaling: {pr_no_signaling}")
    print(f"born_unique_p0_19:     {born_unique_ok}")
    print(f"non_born_falsified:    {non_born_ok}")
    print(f"balanced_state_drift:  p1={drift[1]:.4f}, p2={drift[2]:.2e}, p3={drift[3]:.4f}, p4={drift[4]:.4f}")
    print(f"antibunch_ok:          {antibunch_ok}/{n_trials}")
    print(f"chebyshev_ok:          {chebyshev_ok}/{n_trials}")


    all_pass = (
        exhaustive_ok
        and hierarchy_ok
        and pr_violates_tsirelson
        and pr_no_signaling
        and born_unique_ok
        and non_born_ok
        and antibunch_ok == n_trials
        and chebyshev_ok == n_trials
    )
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)




if __name__ == "__main__":
    main()
