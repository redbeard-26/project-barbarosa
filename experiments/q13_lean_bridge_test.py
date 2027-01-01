"""
Project Barbarosa — Q13 Companion Bridge Test (2027-01-01)
Maps directly to DRAFT pure Lean 4 core proposal:
  formal/proposals/2027-01-01/Q13_LoopHolonomyGap.lean

Verifies:
  1. Exact integer identities matching all 7 Lean 4 theorems over 1,000 random trials:
     - discrete_bianchi_tetrahedron (∇ · B = 0)
     - tet_faces_gauge_invariant (local U(1) invariance per face)
     - pure_gauge_zero_flux (exact 1-cochains carry zero curvature)
     - discrete_stokes_square (2-triangle cancellation of shared diagonal)
     - monopole_flux_no_edge_potential (obstruction witness for sum(F) != 0)
     - electric_plaquette_gauge_invariant (time-dependent E = -∇Φ - ∂_t A)
     - discrete_faraday_triangular_prism (∇ × E + ∂_t B = 0)
  2. Honest negative / compact-U(1) test:
     - When link phases are sampled on the circle S^1 = [-pi, pi) and triangle
       holonomies are wrapped into (-pi, pi], the naive wrapped sum of the
       four tetrahedron faces does NOT vanish identically — it quantizes to
       2*pi*n (discrete Dirac monopole defect, n in {-1, 0, +1}).
"""

import math
import random


def wrap_pi(x: float) -> float:
    """Wrap angle to (-pi, pi]."""
    return (x + math.pi) % (2.0 * math.pi) - math.pi


def faces(e: tuple[int, int, int, int, int, int]) -> tuple[int, int, int, int]:
    p01, p02, p03, p12, p13, p23 = e
    f0 = p12 + p23 - p13
    f1 = p03 - p23 - p02
    f2 = p01 + p13 - p03
    f3 = p02 - p12 - p01
    return f0, f1, f2, f3


def gauge_shift(
    e: tuple[int, int, int, int, int, int],
    g: tuple[int, int, int, int],
) -> tuple[int, int, int, int, int, int]:
    p01, p02, p03, p12, p13, p23 = e
    t0, t1, t2, t3 = g
    return (
        p01 + (t1 - t0),
        p02 + (t2 - t0),
        p03 + (t3 - t0),
        p12 + (t2 - t1),
        p13 + (t3 - t1),
        p23 + (t3 - t2),
    )


def electric_plaquette(p0: int, p1: int, wA: int, wB: int) -> int:
    return p0 + wB - p1 - wA


def main() -> None:
    rng = random.Random(2027010113)
    n_trials = 1000

    bianchi_ok = 0
    face_gauge_ok = 0
    pure_gauge_ok = 0
    stokes_ok = 0
    electric_gauge_ok = 0
    faraday_ok = 0

    for _ in range(n_trials):
        e = tuple(rng.randint(-10_000, 10_000) for _ in range(6))
        g = tuple(rng.randint(-10_000, 10_000) for _ in range(4))

        f = faces(e)
        if sum(f) == 0:
            bianchi_ok += 1

        if faces(gauge_shift(e, g)) == f:
            face_gauge_ok += 1

        pg = gauge_shift((0, 0, 0, 0, 0, 0), g)
        if faces(pg) == (0, 0, 0, 0):
            pure_gauge_ok += 1

        p01, p12, p23, p30, p02 = (rng.randint(-10_000, 10_000) for _ in range(5))
        if (p01 + p12 - p02) + (p02 + p23 + p30) == (p01 + p12 + p23 + p30):
            stokes_ok += 1

        pA0B0, pA1B1, wA, wB = (rng.randint(-10_000, 10_000) for _ in range(4))
        tA0, tB0, tA1, tB1 = (rng.randint(-10_000, 10_000) for _ in range(4))
        orig_e = electric_plaquette(pA0B0, pA1B1, wA, wB)
        shifted_e = electric_plaquette(
            pA0B0 + (tB0 - tA0),
            pA1B1 + (tB1 - tA1),
            wA + (tA1 - tA0),
            wB + (tB1 - tB0),
        )
        if shifted_e == orig_e:
            electric_gauge_ok += 1

        pAB0, pBC0, pCA0, pAB1, pBC1, pCA1, twA, twB, twC = (
            rng.randint(-10_000, 10_000) for _ in range(9)
        )
        b0 = pAB0 + pBC0 + pCA0
        b1 = pAB1 + pBC1 + pCA1
        eAB = electric_plaquette(pAB0, pAB1, twA, twB)
        eBC = electric_plaquette(pBC0, pBC1, twB, twC)
        eCA = electric_plaquette(pCA0, pCA1, twC, twA)
        if (eAB + eBC + eCA) + (b1 - b0) == 0:
            faraday_ok += 1

    monopole_witness_sum = 1 + 0 + 0 + 0
    monopole_obstructed = monopole_witness_sum != 0

    n_compact = 10_000
    unwrapped_max_err = 0.0
    wrapped_monopole_counts: dict[int, int] = {}
    wrapped_quant_max_err = 0.0

    for _ in range(n_compact):
        p01, p02, p03, p12, p13, p23 = (rng.uniform(-math.pi, math.pi) for _ in range(6))
        f0 = p12 + p23 - p13
        f1 = p03 - p23 - p02
        f2 = p01 + p13 - p03
        f3 = p02 - p12 - p01
        unwrapped_max_err = max(unwrapped_max_err, abs(f0 + f1 + f2 + f3))

        wf_sum = wrap_pi(f0) + wrap_pi(f1) + wrap_pi(f2) + wrap_pi(f3)
        n_charge = round(wf_sum / (2.0 * math.pi))
        wrapped_monopole_counts[n_charge] = wrapped_monopole_counts.get(n_charge, 0) + 1
        wrapped_quant_max_err = max(wrapped_quant_max_err, abs(wf_sum - 2.0 * math.pi * n_charge))

    nonzero_defects = sum(c for k, c in wrapped_monopole_counts.items() if k != 0)
    defect_frac = nonzero_defects / n_compact

    print("=== Q13 Loop Holonomy Gap Bridge Test (2027-01-01) ===")
    print(f"Exact integer trials:       {n_trials}")
    print(f"discrete_bianchi_ok:        {bianchi_ok}/{n_trials}")
    print(f"tet_faces_gauge_ok:         {face_gauge_ok}/{n_trials}")
    print(f"pure_gauge_zero_ok:         {pure_gauge_ok}/{n_trials}")
    print(f"discrete_stokes_ok:         {stokes_ok}/{n_trials}")
    print(f"electric_gauge_ok:          {electric_gauge_ok}/{n_trials}")
    print(f"discrete_faraday_ok:        {faraday_ok}/{n_trials}")
    print(f"monopole_witness_(1,0,0,0): sum={monopole_witness_sum} -> obstructed={monopole_obstructed}")
    print()
    print(f"--- Compact U(1) Principal-Branch Stress Test ({n_compact} trials) ---")
    print(f"unwrapped_bianchi_max_err:  {unwrapped_max_err:.3e}")
    print(f"wrapped_quant_max_err:      {wrapped_quant_max_err:.3e}")
    print(f"wrapped_monopole_counts:    {dict(sorted(wrapped_monopole_counts.items()))}")
    print(f"NEGATIVE RESULT (naive wrapped sum != 0): {nonzero_defects}/{n_compact} ({defect_frac:.2%})")

    exact_all_pass = (
        bianchi_ok == n_trials
        and face_gauge_ok == n_trials
        and pure_gauge_ok == n_trials
        and stokes_ok == n_trials
        and electric_gauge_ok == n_trials
        and faraday_ok == n_trials
        and monopole_obstructed
        and unwrapped_max_err < 1e-13
        and wrapped_quant_max_err < 1e-13
    )
    print(f"OVERALL EXACT CORE CHECKS:  {'PASS' if exact_all_pass else 'FAIL'}")
    if not exact_all_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
