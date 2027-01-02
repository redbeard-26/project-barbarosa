"""
Project Barbarosa — Q17 Companion Python Bridge Test
Maps directly to: formal/proposals/2027-01-01/Q17_WeakForceGap.lean
Question: Q17 (Weak Force, Left-Handed Chirality & EWSB)

Validates:
  1. Verified B-TEST-006-29 counterexample (commit 30434358826fb4110442fa11fe1f4dfa9a281930):
     neutral block at g=g'=1 fixes M_Z^2=2, cos^2(theta_W)=1/2, leaves M_W^2 undetermined;
     M_W^2=2 gives rho=2 (refuting rho=1 from neutral identities alone).
  2. Scalar multiplet (T, Y) tree-level Veltman rho formula:
     rho = [T(T+1) - Y^2] / (2*Y^2), exact rational checks for doublet (1/2,1/2),
     triplet (1,1), triplet (1,0), and septet (3,2) + 500-trial sweep.
  3. Chiral projector (P_L, P_R, gamma_5) V-A algebra & Dirac mass L-R mixing
     across 500 randomized trials.

Honest negative results explicitly reported:
  - Neutral block alone CANNOT pin M_W^2 or rho=1 (B-TEST-006-29).
  - rho=1 alone does NOT uniquely select the SM Higgs doublet (septet T=3, Y=2 also gives rho=1).
  - Bare Dirac mass violates pure right-handed decoupling (mixes L and R).
"""

import random
from fractions import Fraction


def w_coeff(t2: int, y2: int) -> int:
    """4 * (T(T+1) - Y^2) with t2 = 2T, y2 = 2Y."""
    return t2 * (t2 + 2) - y2 * y2


def z_coeff(y2: int) -> int:
    """4 * (2 * Y^2) with y2 = 2Y."""
    return 2 * y2 * y2


def satisfies_neutral(m_w_sq: int, m_z_sq: int, g_sq: int, gp_sq: int) -> bool:
    return m_z_sq == g_sq + gp_sq


def satisfies_rho_one(m_w_sq: int, m_z_sq: int, g_sq: int, gp_sq: int) -> bool:
    return m_w_sq * (g_sq + gp_sq) == m_z_sq * g_sq


def proj_l(v: tuple[int, int]) -> tuple[int, int]:
    return (v[0], 0)


def proj_r(v: tuple[int, int]) -> tuple[int, int]:
    return (0, v[1])


def gamma5(v: tuple[int, int]) -> tuple[int, int]:
    return (-v[0], v[1])


def weak_coupling(c: int, v: tuple[int, int]) -> tuple[int, int]:
    return (c * v[0], 0)


def dirac_mass_op(m: int, v: tuple[int, int]) -> tuple[int, int]:
    return (m * v[1], m * v[0])


def main() -> None:
    rng = random.Random(2027010117)
    n_trials = 500

    print("=== Project Barbarosa — Q17 Lean Bridge Test ===")
    print(f"Trials: {n_trials} (seed=2027010117)")

    # Part 1: B-TEST-006-29 charged-mass counterexample
    ce_neutral = satisfies_neutral(2, 2, 1, 1)
    ce_rho_one = satisfies_rho_one(2, 2, 1, 1)
    ce_rho_val = Fraction(2 * (1 + 1), 2 * 1)
    print("\n[Part 1] B-TEST-006-29 Counterexample (g=g'=1, M_Z^2=2, M_W^2=2):")
    print(f"  satisfies_neutral_block : {ce_neutral}")
    print(f"  satisfies_rho_one       : {ce_rho_one}  (NEGATIVE RESULT: rho={ce_rho_val} != 1)")
    assert ce_neutral is True
    assert ce_rho_one is False
    assert ce_rho_val == Fraction(2, 1)

    # Part 2: Scalar multiplet (T, Y) Veltman rho analysis
    multiplets = [
        ("SM Higgs doublet (T=1/2, Y=1/2)", 1, 1),
        ("Complex triplet  (T=1,   Y=1)",   2, 2),
        ("Real/cpx triplet (T=1,   Y=0)",   2, 0),
        ("Higher septet    (T=3,   Y=2)",   6, 4),
    ]
    print("\n[Part 2] Tree-Level Veltman rho by Scalar Multiplet (T, Y):")
    rho_one_matches = []
    for name, t2, y2 in multiplets:
        wc = w_coeff(t2, y2)
        zc = z_coeff(y2)
        if zc == 0:
            rho_str = "INF (M_Z=0)"
            is_one = False
        else:
            rho = Fraction(wc, zc)
            rho_str = str(rho)
            is_one = (rho == 1)
        if is_one:
            rho_one_matches.append(name)
        print(f"  {name}: wCoeff={wc:2d}, zCoeff={zc:2d}, rho={rho_str}, rho==1: {is_one}")

    assert w_coeff(1, 1) == z_coeff(1) == 2
    assert w_coeff(2, 2) == 4 and z_coeff(2) == 8
    assert w_coeff(6, 4) == z_coeff(4) == 32
    print(f"  Multiplets with rho==1  : {len(rho_one_matches)} "
          f"(NEGATIVE RESULT: rho=1 is NOT unique to the doublet)")

    # 500-trial check of custodial equivalence iff and doublet rho=1
    iff_ok = 0
    doublet_rho_ok = 0
    for _ in range(n_trials):
        t2 = rng.randint(0, 12)
        y2 = rng.randint(-t2, t2)
        if (w_coeff(t2, y2) == z_coeff(y2)) == (t2 * (t2 + 2) == 3 * y2 * y2):
            iff_ok += 1
        g_sq = rng.randint(1, 50)
        gp_sq = rng.randint(1, 50)
        if satisfies_rho_one(w_coeff(1, 1) * g_sq, z_coeff(1) * (g_sq + gp_sq), g_sq, gp_sq):
            doublet_rho_ok += 1

    print(f"  custodial_iff_ok        : {iff_ok}/{n_trials}")
    print(f"  doublet_rho_one_ok      : {doublet_rho_ok}/{n_trials}")
    assert iff_ok == n_trials
    assert doublet_rho_ok == n_trials

    # Part 3: Chiral projector & V-A left-handed coupling algebra
    proj_ok = 0
    weak_ok = 0
    dirac_mix_ok = 0
    for _ in range(n_trials):
        v = (rng.randint(-500, 500), rng.randint(-500, 500))
        c = rng.randint(-50, 50)
        m = rng.randint(1, 50)
        if (
            proj_l(proj_l(v)) == proj_l(v)
            and proj_r(proj_r(v)) == proj_r(v)
            and proj_l(proj_r(v)) == (0, 0)
            and proj_r(proj_l(v)) == (0, 0)
            and (proj_l(v)[0] + proj_r(v)[0], proj_l(v)[1] + proj_r(v)[1]) == v
            and gamma5(gamma5(v)) == v
            and gamma5(proj_l(v)) == (-proj_l(v)[0], 0)
            and gamma5(proj_r(v)) == (0, proj_r(v)[1])
        ):
            proj_ok += 1
        if (
            weak_coupling(c, proj_r(v)) == (0, 0)
            and weak_coupling(c, proj_l(v)) == proj_l(weak_coupling(c, v))
        ):
            weak_ok += 1
        if (
            proj_l(dirac_mass_op(m, proj_r(v))) == (m * v[1], 0)
            and proj_r(dirac_mass_op(m, proj_l(v))) == (0, m * v[0])
        ):
            dirac_mix_ok += 1

    # Negative check: bare Dirac mass breaks pure right-handed decoupling
    dirac_witness_nonzero = (dirac_mass_op(1, proj_r((0, 1))) != (0, 0))
    print("\n[Part 3] Chiral Projector & V-A Left-Handed Coupling Algebra:")
    print(f"  proj_gamma5_ok          : {proj_ok}/{n_trials}")
    print(f"  weak_VA_decoupling_ok   : {weak_ok}/{n_trials}")
    print(f"  dirac_LR_mixing_ok      : {dirac_mix_ok}/{n_trials}")
    print(f"  bare_dirac_breaks_R0    : {dirac_witness_nonzero} (NEGATIVE RESULT: mixes L<->R)")
    assert proj_ok == n_trials
    assert weak_ok == n_trials
    assert dirac_mix_ok == n_trials
    assert dirac_witness_nonzero is True

    print("\nOVERALL BRIDGE VERIFICATION: PASS (with 3 honest negative/non-uniqueness results recorded)")


if __name__ == "__main__":
    main()
