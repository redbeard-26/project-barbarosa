#!/usr/bin/env python3
"""
Project Barbarosa — Round 4 Python Bridge Verification for Lean 4 Module 10
Exact rational arithmetic (`fractions.Fraction`) mirroring every definition and
theorem in Module10_RCHOQuantumNumbersAndAnomalies.lean.
"""

from fractions import Fraction as F

multiplets = [
    ("nu_L",   F(1), F(0), F(1, 2),  F(0),    F(3, 4), F(0)),
    ("e_L",    F(1), F(0), F(-1, 2), F(0),    F(3, 4), F(0)),
    ("u_R^c",  F(3), F(1), F(0),     F(-1,2), F(0),    F(4, 3)),
    ("d_R^c",  F(3), F(1), F(0),     F(1, 2), F(0),    F(4, 3)),
    ("u_L",    F(3), F(2), F(1, 2),  F(0),    F(3, 4), F(4, 3)),
    ("d_L",    F(3), F(2), F(-1, 2), F(0),    F(3, 4), F(4, 3)),
    ("nu_R^c", F(1), F(3), F(0),     F(-1,2), F(0),    F(0)),
    ("e_R^c",  F(1), F(3), F(0),     F(1, 2), F(0),    F(0)),
]

def Y(nw, t3r):
    return (nw - F(3, 2)) / 3 + t3r

def Q(t3l, nw, t3r):
    return t3l + Y(nw, t3r)

def BL(nw):
    return F(2, 3) * (nw - F(3, 2))

allowed_Q = {F(0), F(-1), F(1), F(2, 3), F(-2, 3), F(-1, 3), F(1, 3)}

print("=" * 78)
print("PROJECT BARBAROSA — ROUND 4: MODULE 10 EXACT RATIONAL BRIDGE VERIFICATION")
print("=" * 78)

# 10A
total_weyl = sum(m[1] for m in multiplets)
charges_ok = all(Q(m[3], m[2], m[4]) in allowed_Q for m in multiplets)
print(f"[10A] Total Weyl states = {total_weyl} (expected 16) | All Q in allowed set = {charges_ok}")
assert total_weyl == 16 and charges_ok

# 10B
bl_ok = all(Y(m[2], m[4]) == BL(m[2]) / 2 + m[4] for m in multiplets)
print(f"[10B] Y == (B-L)/2 + T_3R|_odd for all multiplets = {bl_ok}")
assert bl_ok

# 10C
a_Y   = sum(m[1] * Y(m[2], m[4]) for m in multiplets)
a_Y3  = sum(m[1] * Y(m[2], m[4])**3 for m in multiplets)
a_2LY = sum(m[1] * m[5] * Y(m[2], m[4]) for m in multiplets)
a_3cY = sum(m[1] * m[6] * Y(m[2], m[4]) for m in multiplets)
print(f"[10C] Anomalies: sum(Y)={a_Y}, sum(Y^3)={a_Y3}, sum(C2L*Y)={a_2LY}, sum(C2c*Y)={a_3cY}")
assert (a_Y, a_Y3, a_2LY, a_3cY) == (0, 0, 0, 0)

# 10D
tr_T3L2 = sum(m[1] * m[3]**2 for m in multiplets)
tr_Y2   = sum(m[1] * Y(m[2], m[4])**2 for m in multiplets)
tr_Q2   = sum(m[1] * Q(m[3], m[2], m[4])**2 for m in multiplets)
sin2w   = tr_T3L2 / tr_Q2
print(f"[10D] Tr(T3L^2)={tr_T3L2}, Tr(Y^2)={tr_Y2}, Tr(Q^2)={tr_Q2}, sin^2(theta_W)={sin2w} ({float(sin2w):.6f})")
assert (tr_T3L2, tr_Y2, tr_Q2, sin2w) == (F(2), F(10, 3), F(16, 3), F(3, 8))

# 10E
def c_sph(ng, nh):
    return (8 * ng + 4 * nh) / (22 * ng + 13 * nh)

nu_rc = multiplets[6]
print(f"[10E] nu_R^c nu_R^c: dQ={2*Q(nu_rc[3], nu_rc[2], nu_rc[4])}, dY={2*Y(nu_rc[2], nu_rc[4])}, d(B-L)={2*BL(nu_rc[2])}")
print(f"      c_sph(3,1)={c_sph(F(3), F(1))} | c_sph(3,2)={c_sph(F(3), F(2))}")
assert c_sph(F(3), F(1)) == F(28, 79) and c_sph(F(3), F(2)) == F(8, 23)

print("=" * 78)
print("ALL 5 MODULE 10 EXACT RATIONAL THEOREM IDENTITIES VERIFIED.")
print("Honest status: DRAFT (zero `sorry`) pending live Lean 4 kernel check at live.lean-lang.org.")
print("=" * 78)
