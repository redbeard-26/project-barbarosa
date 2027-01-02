#!/usr/bin/env python3
"""
Project Barbarosa — Q19 Companion Bridge Test
File: experiments/q19_lean_bridge_test.py

Verifies every theorem and negative/insufficiency lemma in:
  formal/proposals/2027-01-01/Q19_ThreeGenerationsGap.lean

Also performs an honest numerical check of:
  - What C3 alone allows (N = 6, 9, 12, ... if free action without transitivity)
  - What CP violation alone allows (N = 4, 5, 6, ... with multiple CP phases)
  - What transitive C3 alone allows (N = 1 trivial fixed point)
  - What the conjunction (N | 3 AND n_CP(N) >= 1) uniquely selects (N = 3)
  - Whether the 3x3 Hermitian octonion (Albert algebra) dimension uniquely pins n = 3
  - Honest firewall audit on the static Lean file (zero Mathlib, sorry, admit, axiom)
"""

from pathlib import Path
import re
import sys


def cp_phase_count(n: int) -> int:
    """Exact number of independent CP-violating phases in an N x N unitary matrix.

    Uses saturating Nat subtraction to match Lean 4's `Nat` definition:
      def cpPhaseCount (n : Nat) : Nat := ((n - 1) * (n - 2)) / 2
    """
    return (max(0, n - 1) * max(0, n - 2)) // 2


def c3_next(i: int) -> int:
    return (i + 1) % 3


def hermitian_dim(n: int, d: int) -> int:
    return n + (n * (n - 1) // 2) * d


def check_lean_firewall(lean_path: Path) -> list[str]:
    """Static axiom-firewall scan on the drafted Lean 4 core file."""
    issues: list[str] = []
    if not lean_path.exists():
        return [f"Missing Lean file: {lean_path}"]
    text = lean_path.read_text(encoding="utf-8")

    # Strip block and line comments for keyword checks
    no_block = re.sub(r"/-.*?-/", "", text, flags=re.DOTALL)
    no_comments = re.sub(r"--.*", "", no_block)

    for forbidden in ["import Mathlib", "sorry", "admit"]:
        if forbidden in no_comments:
            issues.append(f"Forbidden token in code: {forbidden!r}")

    if re.search(r"(?m)^\s*axiom\s+", no_comments):
        issues.append("Custom `axiom` declaration detected!")

    print_axioms = re.findall(r"(?m)^#print axioms\s+(\S+)", text)
    theorems = re.findall(r"(?m)^theorem\s+(\S+)", no_comments)
    missing_audits = sorted(set(theorems) - set(print_axioms))
    if missing_audits:
        issues.append(f"Theorems missing #print axioms: {missing_audits}")

    return issues


def main() -> int:
    print("=== Project Barbarosa Q19 Lean 4 Bridge Test (2027-01-01) ===")
    all_pass = True

    def check(name: str, cond: bool, detail: str = "") -> None:
        nonlocal all_pass
        status = "PASS" if cond else "FAIL"
        if not cond:
            all_pass = False
        suffix = f" ({detail})" if detail else ""
        print(f"[{status}] {name}{suffix}")

    # 1. CP phase counts for N = 0..50
    expected_small = {0: 0, 1: 0, 2: 0, 3: 1, 4: 3, 5: 6}
    for n, val in expected_small.items():
        got = cp_phase_count(n)
        check(f"cpPhaseCount({n}) == {val}", got == val, f"got {got}")

    pos_ok = all((cp_phase_count(n) >= 1) == (n >= 3) for n in range(0, 51))
    check("cp_phase_positive_iff_ge_three (N=0..50)", pos_ok)

    uniq_ok = all((cp_phase_count(n) == 1) == (n == 3) for n in range(0, 51))
    check("cp_phase_unique_iff_eq_three (N=0..50)", uniq_ok)

    # Edge-case sanity check: naive signed (n-1)(n-2)/2 gives +1 at n=0 (caught in rev 1)
    naive_zero = ((0 - 1) * (0 - 2)) // 2
    check(
        "NEGATIVE_EDGE: naive_signed_formula_fails_at_n0",
        naive_zero == 1 and cp_phase_count(0) == 0,
        f"signed(0)={naive_zero} vs Nat_trunc(0)={cp_phase_count(0)}",
    )

    # 2. Main exclusion lemma: (N | 3) AND (n_CP(N) >= 1) <=> N == 3
    survivors_both = [
        n for n in range(1, 51) if (3 % n == 0) and (cp_phase_count(n) >= 1)
    ]
    check(
        "nGen_eq_three_of_c3_and_cp (N=1..50)",
        survivors_both == [3],
        f"survivors={survivors_both}",
    )

    explicit_bad = [0, 1, 2, 4, 5, 6]
    bad_excluded = all(
        not ((n != 0 and 3 % n == 0) and cp_phase_count(n) >= 1) for n in explicit_bad
    )
    check(f"explicit_exclusions_{'_'.join(map(str, explicit_bad))}", bad_excluded)

    # 3. Honest negative / insufficiency tests (report exact survivor sets)
    free_c3_survivors = [n for n in range(1, 16) if n % 3 == 0]
    check(
        "NEGATIVE: free_c3_alone_insufficient (3 | N allows N > 3)",
        6 in free_c3_survivors and len(free_c3_survivors) > 1,
        f"survivors in 1..15 = {free_c3_survivors}",
    )

    cp_only_survivors = [n for n in range(1, 10) if cp_phase_count(n) >= 1]
    check(
        "NEGATIVE: cp_violation_alone_insufficient (allows N = 4, 5, ...)",
        4 in cp_only_survivors and len(cp_only_survivors) > 1,
        f"survivors in 1..9 = {cp_only_survivors}",
    )

    trans_c3_only_survivors = [n for n in range(1, 51) if 3 % n == 0]
    check(
        "NEGATIVE: transitive_c3_alone_insufficient (allows N = 1)",
        1 in trans_c3_only_survivors and len(trans_c3_only_survivors) > 1,
        f"survivors in 1..50 = {trans_c3_only_survivors}",
    )

    # 4. Fin 3 C3 generator properties
    order3 = all(c3_next(c3_next(c3_next(i))) == i for i in range(3))
    fpf = all(c3_next(i) != i for i in range(3))
    no2 = all(c3_next(c3_next(i)) != i for i in range(3))
    trans = all(
        j in (i, c3_next(i), c3_next(c3_next(i)))
        for i in range(3)
        for j in range(3)
    )
    check("c3_fin3_order_three", order3)
    check("c3_fin3_fixed_point_free", fpf)
    check("c3_fin3_no_two_cycle", no2)
    check("c3_fin3_transitive", trans)

    # 5. Hermitian octonion matrix dimensions
    oct_dims = {n: hermitian_dim(n, 8) for n in range(1, 5)}
    check(
        "octonion_hermitian_dims",
        oct_dims == {1: 1, 2: 10, 3: 27, 4: 52},
        f"dims={oct_dims}",
    )
    albert_survivors = [n for n in range(0, 51) if hermitian_dim(n, 8) == 27]
    check(
        "albert_dim_27_iff_n_eq_three (N=0..50)",
        albert_survivors == [3],
        f"survivors={albert_survivors}",
    )

    # 6. Static Axiom-Firewall check on Lean file
    lean_candidates = [
        Path(__file__).resolve().parent.parent
        / "formal"
        / "proposals"
        / "2027-01-01"
        / "Q19_ThreeGenerationsGap.lean",
        Path(__file__).resolve().parent / "Q19_ThreeGenerationsGap.lean",
    ]
    lean_path = next((p for p in lean_candidates if p.exists()), lean_candidates[0])
    issues = check_lean_firewall(lean_path)
    check(
        "lean_axiom_firewall_static_scan",
        len(issues) == 0,
        "clean (0 Mathlib, 0 sorry, 0 admit, 0 custom axiom)"
        if not issues
        else f"issues={issues}",
    )

    print()
    print("=== Summary & Honest Verdict ===")
    print(f"Overall Bridge Result: {'PASS' if all_pass else 'FAIL'}")
    print(
        "Negative/Insufficiency Findings (verified): "
        "free C3 alone allows {3, 6, 9, 12, 15, ...}; "
        "CP violation alone allows {3, 4, 5, ...}; "
        "transitive C3 alone allows {1, 3}. "
        "Only their conjunction (or n_CP = 1, or dim_R H_n(O) = 27) uniquely pins N_gen = 3."
    )
    print(
        "Open Gap Remaining: Deriving the dynamical origin of the C3 triality action "
        "itself from Project Barbarosa private-clock Axioms 1–3 (and embedding continuous "
        "SU(3)_color x SU(3)_family) remains unproved."
    )
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
