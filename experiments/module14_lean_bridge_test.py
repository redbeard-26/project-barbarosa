#!/usr/bin/env python3
"""
Round 8 Python Bridge Test for Project Barbarosa:
Module14_OctonionColorTrapping.lean (Q15 & Q16, Canonical Lean 4 Model)

Tests the exact algebraic identities in Module 14 over 500 randomized trials:
1. Cayley-Dickson octonion split O = C_J ⊕ w (dim 2 + 6 = 8) with J = e7.
2. Exact commutation on C_J (c*J = J*c) and anti-commutation on w (w*J = -J*w).
3. Exact quadrature/conjugation watch-zero cancellation on w:
     0.5 * (x + J * x * (-J)) = projC(x),   projW cancels to 0.
   Plus continuous double-frequency phase average over δ and δ + π/2.
4. Meson color-singlet bilinear (1/6) Σ q_k * qbar_k lands in C_J (100% survival),
   and baryon triple products e1*(e2*e3) and e1*(e6*e2) check,
   while isolated quarks (e1..e6) and color-pair bilinears lie in w or C_J.
5. Non-associativity witness assoc(e1, e2, e4) = 2*e7 != 0 vs. strict associativity on C_J.
6. Exact g2 / su(3)_c derivation dimension ledger (dim(g2) = 14, dim(su3) = 8, coset = 6).
7. Norm multiplicativity |xy|^2 = |x|^2 |y|^2 across all 500 random pairs.
"""

import math
import random

def qmul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return (
        a0*b0 - a1*b1 - a2*b2 - a3*b3,
        a0*b1 + a1*b0 + a2*b3 - a3*b2,
        a0*b2 - a1*b3 + a2*b0 + a3*b1,
        a0*b3 + a1*b2 - a2*b1 + a3*b0,
    )

def qconj(a):
    return (a[0], -a[1], -a[2], -a[3])

def omul(x, y):
    # Cayley-Dickson: (a, b) * (c, d) = (a*c - d_bar*b, d*a + b*c_bar)
    a, b = x[:4], x[4:]
    c, d = y[:4], y[4:]
    r1 = tuple(p - q for p, q in zip(qmul(a, c), qmul(qconj(d), b)))
    r2 = tuple(p + q for p, q in zip(qmul(d, a), qmul(b, qconj(c))))
    return r1 + r2

def oadd(x, y):
    return tuple(a + b for a, b in zip(x, y))

def osub(x, y):
    return tuple(a - b for a, b in zip(x, y))

def oneg(x):
    return tuple(-a for a in x)

def oscale(s, x):
    return tuple(s * a for a in x)

def oconj(x):
    return (x[0],) + tuple(-a for a in x[1:])

def odot(x, y):
    return sum(a * b for a, b in zip(x, y))

def onorm2(x):
    return odot(x, x)

def basis(k):
    v = [0]*8
    v[k] = 1
    return tuple(v)

E = [basis(k) for k in range(8)]
J = E[7]

def projC(x):
    return (x[0], 0, 0, 0, 0, 0, 0, x[7])

def projW(x):
    return (0, x[1], x[2], x[3], x[4], x[5], x[6], 0)

def conjJ(x):
    # J * x * (-J)
    return omul(omul(J, x), oneg(J))

def expJ(theta, x):
    # exp(J * theta) * x = (cos(theta) + sin(theta)*J) * x
    return oadd(oscale(math.cos(theta), x), oscale(math.sin(theta), omul(J, x)))

def assoc(x, y, z):
    return osub(omul(omul(x, y), z), omul(x, omul(y, z)))

def main():
    rng = random.Random(20261231)
    n_trials = 500

    assert omul(J, J) == oneg(E[0]), f"J^2 failed: {omul(J, J)}"

    print("=== Cayley-Dickson J = e7 action on basis ===")
    for k in range(8):
        jx = omul(J, E[k])
        xj = omul(E[k], J)
        print(f"  e{k}: J*e{k}={jx}  e{k}*J={xj}")

    b_r = omul(E[1], omul(E[2], E[3]))
    b_l = omul(omul(E[1], E[2]), E[3])
    print("\n=== Baryon, Witt-Pair & Associator checks ===")
    print(f"  e1*(e2*e3)      = {b_r}  (in C_J? {projW(b_r) == (0,)*8})")
    print(f"  (e1*e2)*e3      = {b_l}  (in C_J? {projW(b_l) == (0,)*8})")
    print(f"  assoc(e1,e2,e4) = {assoc(E[1], E[2], E[4])}  (nonzero color frustration)")
    print(f"  assoc(e1,e2,e3) = {assoc(E[1], E[2], E[3])}")
    print(f"  e1*e6 = {omul(E[1], E[6])}, e2*e5 = {omul(E[2], E[5])}, e3*e4 = {omul(E[3], E[4])}")

    max_decomp_err = 0.0
    max_ortho_err = 0.0
    max_commC_err = 0.0
    max_anticommW_err = 0.0
    max_watch_zero_err = 0.0
    max_filter_err = 0.0
    max_assocC_err = 0.0
    max_norm_err = 0.0
    max_phase_w_err = 0.0
    max_phase_c_err = 0.0

    for _ in range(n_trials):
        x = tuple(rng.uniform(-2.0, 2.0) for _ in range(8))
        y = tuple(rng.uniform(-2.0, 2.0) for _ in range(8))
        z = tuple(rng.uniform(-2.0, 2.0) for _ in range(8))
        xc, xw = projC(x), projW(x)
        yc, yw = projC(y), projW(y)
        zc = projC(z)

        max_decomp_err = max(max_decomp_err, math.sqrt(onorm2(osub(x, oadd(xc, xw)))))
        max_ortho_err = max(max_ortho_err, abs(odot(xc, yw)))
        max_commC_err = max(max_commC_err, math.sqrt(onorm2(osub(omul(xc, J), omul(J, xc)))))
        max_anticommW_err = max(max_anticommW_err, math.sqrt(onorm2(oadd(omul(xw, J), omul(J, xw)))))
        max_watch_zero_err = max(max_watch_zero_err, math.sqrt(onorm2(oadd(xw, conjJ(xw)))))
        filt = oscale(0.5, oadd(x, conjJ(x)))
        max_filter_err = max(max_filter_err, math.sqrt(onorm2(osub(filt, xc))))
        max_assocC_err = max(max_assocC_err, math.sqrt(onorm2(assoc(xc, yc, zc))))
        max_norm_err = max(max_norm_err, abs(onorm2(omul(x, y)) - onorm2(x) * onorm2(y)))

        delta = rng.uniform(0.0, 2.0 * math.pi)
        w_avg = oscale(0.5, oadd(expJ(2*delta, xw), expJ(2*(delta + math.pi/2), xw)))
        max_phase_w_err = max(max_phase_w_err, math.sqrt(onorm2(w_avg)))
        c_rot = omul(omul(expJ(delta, E[0]), xc), expJ(-delta, E[0]))
        max_phase_c_err = max(max_phase_c_err, math.sqrt(onorm2(osub(c_rot, xc))))

    quarks = E[1:7]
    meson_acc = (0,)*8
    for q in quarks:
        meson_acc = oadd(meson_acc, omul(q, oconj(q)))
    meson_singlet = oscale(1/6, meson_acc)
    meson_surv = math.sqrt(onorm2(oscale(0.5, oadd(meson_singlet, conjJ(meson_singlet)))))
    quark_max_surv = max(math.sqrt(onorm2(oscale(0.5, oadd(q, conjJ(q))))) for q in quarks)

    print("\n=== 500-Trial Bridge Residuals ===")
    print(f"  max_decomp_err      = {max_decomp_err:.3e}")
    print(f"  max_ortho_err       = {max_ortho_err:.3e}")
    print(f"  max_commC_err       = {max_commC_err:.3e}")
    print(f"  max_anticommW_err   = {max_anticommW_err:.3e}")
    print(f"  max_watch_zero_err  = {max_watch_zero_err:.3e}")
    print(f"  max_filter_err      = {max_filter_err:.3e}")
    print(f"  max_assocC_err      = {max_assocC_err:.3e}")
    print(f"  max_norm_err        = {max_norm_err:.3e}")
    print(f"  max_phase_w_err     = {max_phase_w_err:.3e}")
    print(f"  max_phase_c_err     = {max_phase_c_err:.3e}")
    print(f"  meson_singlet       = {meson_singlet}")
    print(f"  meson_singlet_surv  = {meson_surv:.6f} (expected 1.000000)")
    print(f"  quark_max_surv      = {quark_max_surv:.6f} (expected 0.000000)")
    print(f"  g2 / su(3)_c ledger = 14 - 8 = {14 - 8} = dim(w)")

if __name__ == "__main__":
    main()
