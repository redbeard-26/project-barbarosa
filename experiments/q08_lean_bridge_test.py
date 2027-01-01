"""
Project Barbarosa — Q08 Companion Bridge Test (2027-01-01)
Maps directly to pure Lean 4 core proposal:
  formal/proposals/2027-01-01/Q08_BellTsirelsonGap.lean

Targets:
  - Q08: Exact CHSH Tsirelson bound (S^2 <= 8 D^2) derived from general 4-mode
         unit-diagonal Gram positivity (arbitrary qA, qB; no Hilbert space axioms),
         exact isotropic PSD iff characterization, rational Bell-violating witness
         (e = 239, D = 338, S/D = 478/169 > 2), arbitrary-weight LHV convex mixtures,
         and honest negative results (no-signaling != PSD; nonzero qA/qB boundary).
"""

import math
import random
import numpy as np


def quad_form4(D: float, qA: float, qB: float, e00: float, e01: float, e10: float, e11: float,
               v: tuple[float, float, float, float]) -> float:
    v0, v1, v2, v3 = v
    return (
        D * (v0 * v0 + v1 * v1 + v2 * v2 + v3 * v3)
        + 2.0 * qA * v0 * v1
        + 2.0 * qB * v2 * v3
        + 2.0 * e00 * v0 * v2
        + 2.0 * e01 * v0 * v3
        + 2.0 * e10 * v1 * v2
        + 2.0 * e11 * v1 * v3
    )


def gram_matrix(D: float, qA: float, qB: float,
                e00: float, e01: float, e10: float, e11: float) -> np.ndarray:
    return np.array([
        [D,   qA,  e00, e01],
        [qA,  D,   e10, e11],
        [e00, e10, D,   qB],
        [e01, e11, qB,  D],
    ], dtype=float)


def main() -> None:
    rng = random.Random(2027010108)
    np_rng = np.random.default_rng(2027010108)
    n_trials = 500

    # 1. Exact quadrature cancellation check (500 arbitrary Q with nonzero qA, qB)
    quad_pos_max_err = 0
    quad_neg_max_err = 0
    for _ in range(n_trials):
        D = rng.randint(1, 50)
        qA = rng.randint(-50, 50)
        qB = rng.randint(-50, 50)
        e00 = rng.randint(-50, 50)
        e01 = rng.randint(-50, 50)
        e10 = rng.randint(-50, 50)
        e11 = rng.randint(-50, 50)
        k = rng.randint(-20, 20)
        m = rng.randint(-20, 20)
        S = e00 + e01 + e10 - e11

        lhs_pos = (
            quad_form4(D, qA, qB, e00, e01, e10, e11, (k, 0, -m, -m))
            + quad_form4(D, qA, qB, e00, e01, e10, e11, (0, k, -m, m))
        )
        rhs_pos = 2 * (D * k * k - S * k * m + 2 * D * m * m)
        quad_pos_max_err = max(quad_pos_max_err, abs(lhs_pos - rhs_pos))

        lhs_neg = (
            quad_form4(D, qA, qB, e00, e01, e10, e11, (k, 0, m, m))
            + quad_form4(D, qA, qB, e00, e01, e10, e11, (0, k, m, -m))
        )
        rhs_neg = 2 * (D * k * k + S * k * m + 2 * D * m * m)
        quad_neg_max_err = max(quad_neg_max_err, abs(lhs_neg - rhs_neg))

    # 2. Random general unit-diagonal PSD Gram matrices (nonzero qA, qB) obey S^2 <= 8
    max_S_psd = 0.0
    psd_bound_ok = 0
    for _ in range(n_trials):
        X = np_rng.normal(size=(4, 4))
        norms = np.linalg.norm(X, axis=1, keepdims=True)
        X = X / norms
        Q = X @ X.T  # guaranteed PSD with unit diagonals, arbitrary qA, qB
        S = Q[0, 2] + Q[0, 3] + Q[1, 2] - Q[1, 3]
        max_S_psd = max(max_S_psd, abs(S))
        if S * S <= 8.0 + 1e-12:
            psd_bound_ok += 1

    # 3. Isotropic SOS factorization identity & iff boundary
    iso_sos_max_err = 0
    for _ in range(n_trials):
        D = rng.randint(1, 30)
        e = rng.randint(-30, 30)
        v0, v1, v2, v3 = (rng.randint(-15, 15) for _ in range(4))
        lhs = D * quad_form4(D, 0, 0, e, e, e, -e, (v0, v1, v2, v3))
        rhs = (
            (D * v0 + e * (v2 + v3)) ** 2
            + (D * v1 + e * (v2 - v3)) ** 2
            + (D * D - 2 * e * e) * (v2 * v2 + v3 * v3)
        )
        iso_sos_max_err = max(iso_sos_max_err, abs(lhs - rhs))

    # Exact rational Bell-violating PSD witness (e=239, D=338)
    D_w, e_w = 338, 239
    S_w = 4 * e_w
    Q_w = gram_matrix(D_w, 0, 0, e_w, e_w, e_w, -e_w)
    min_eig_w = float(np.linalg.eigvalsh(Q_w / D_w)[0])
    witness_ok = (2 * e_w * e_w <= D_w * D_w) and (S_w > 2 * D_w) and (S_w * S_w <= 8 * D_w * D_w)

    # 4. Negative controls: super-Tsirelson tables satisfy marginal no-signaling yet fail PSD
    Q_pr = gram_matrix(1, 0, 0, 1, 1, 1, -1)
    min_eig_pr = float(np.linalg.eigvalsh(Q_pr)[0])
    # Direct integer witness used in Lean proof: v1=(4,0,-2,-2), v2=(0,4,-2,2)
    pr_w1 = quad_form4(1, 0, 0, 1, 1, 1, -1, (4, 0, -2, -2))
    pr_w2 = quad_form4(1, 0, 0, 1, 1, 1, -1, (0, 4, -2, 2))

    Q_29 = gram_matrix(40, 0, 0, 29, 29, 29, -29)
    min_eig_29 = float(np.linalg.eigvalsh(Q_29 / 40.0)[0])
    s29_w1 = quad_form4(40, 0, 0, 29, 29, 29, -29, (116, 0, -80, -80))
    s29_w2 = quad_form4(40, 0, 0, 29, 29, 29, -29, (0, 116, -80, 80))

    # 5. Negative control: nonzero internal overlap (qA = 0.5, qB = 0) at exact e = 1/sqrt(2)
    #    Even though each correlator |e_ij| = 1/sqrt(2), nonzero qA breaks PSD!
    e_ts = 1.0 / math.sqrt(2.0)
    Q_nonzero_qA = gram_matrix(1.0, 0.5, 0.0, e_ts, e_ts, e_ts, -e_ts)
    min_eig_nonzero_qA = float(np.linalg.eigvalsh(Q_nonzero_qA)[0])

    # 6. Arbitrary finite convex mixtures of all 16 LHV assignments (500 trials)
    all_lhv = [
        (a0, a1, b0, b1)
        for a0 in (-1, 1) for a1 in (-1, 1) for b0 in (-1, 1) for b1 in (-1, 1)
    ]
    lhv_mix_ok = 0
    max_S_lhv = 0.0
    for _ in range(n_trials):
        k_len = rng.randint(1, 32)
        weights = [rng.randint(0, 100) for _ in range(k_len)]
        W = sum(weights)
        if W == 0:
            weights[0] = 1
            W = 1
        mix = [(w, rng.choice(all_lhv)) for w in weights]
        w_sum = sum(w * (x[0] * (x[2] + x[3]) + x[1] * (x[2] - x[3])) for w, x in mix)
        max_S_lhv = max(max_S_lhv, abs(w_sum) / W)
        if -2 * W <= w_sum <= 2 * W:
            lhv_mix_ok += 1

    print("=== Q08 Lean Bridge Test (2027-01-01) ===")
    print(f"Trials: {n_trials}")
    print(f"quadrature_pos_max_err:      {quad_pos_max_err}")
    print(f"quadrature_neg_max_err:      {quad_neg_max_err}")
    print(f"general_psd_bound_ok:        {psd_bound_ok}/{n_trials} (max |S|={max_S_psd:.6f} <= {2*math.sqrt(2):.6f})")
    print(f"isotropic_sos_max_err:       {iso_sos_max_err}")
    print(f"rational_witness_338_239:    S/D={S_w}/{D_w}={S_w/D_w:.8f}, gap={2*math.sqrt(2)-S_w/D_w:.2e}, min_eig={min_eig_w:.2e}, ok={witness_ok}")
    print(f"lhv_convex_mixture_ok:       {lhv_mix_ok}/{n_trials} (max |S_mix|={max_S_lhv:.6f} <= 2.000000)")
    print("--- Honest Negative Controls ---")
    print(f"PR_box (S=4.0, NS=True):     min_eig={min_eig_pr:.6f}, Q(v1)+Q(v2)={pr_w1+pr_w2} (FAILS PSD)")
    print(f"Super_2.9 (S=2.9, NS=True):  min_eig={min_eig_29:.6f}, Q(v1)+Q(v2)={s29_w1+s29_w2} (FAILS PSD)")
    print(f"Nonzero_qA=0.5 at S=2sqrt2:  min_eig={min_eig_nonzero_qA:.6f} (FAILS PSD despite |e|=1/sqrt(2))")

    all_pass = (
        quad_pos_max_err == 0
        and quad_neg_max_err == 0
        and psd_bound_ok == n_trials
        and iso_sos_max_err == 0
        and witness_ok
        and lhv_mix_ok == n_trials
        and min_eig_pr < 0
        and (pr_w1 + pr_w2) < 0
        and min_eig_29 < 0
        and (s29_w1 + s29_w2) < 0
        and min_eig_nonzero_qA < 0
    )
    print(f"OVERALL: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
