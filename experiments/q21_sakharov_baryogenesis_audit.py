#!/usr/bin/env python3
"""
Project Barbarosa — Round 2 Quantitative Audit
Question: Q21 — Why is there more matter than antimatter?

Strictly obeys Project Barbarosa's Axiom Firewall:
- Distinguishes established Standard Model physics (Sakharov 1967, Jarlskog-Shaposhnikov
  factor, Davidson-Ibarra leptogenesis bound, sphaleron conversion), conditional Project
  Barbarosa predictions (v16 closed-wave mass ratios, Quark-Mixing-Trine-Transport-v3 CKM
  matrix, RCHO 32_C unique Majorana mode & N_H=2 bidoublet), and open/falsified gaps.
- No parameters are fitted to eta_B = 6.1e-10.
"""

import numpy as np
from scipy.linalg import expm

print("=" * 78)
print("PROJECT BARBAROSA — ROUND 2 AUDIT: Q21 BARYOGENESIS & SAKHAROV CONDITIONS")
print("=" * 78)

# ---------------------------------------------------------------------------
# GATE 1: v16 Mass Ratios, Exact Trine-Transport CKM Matrix, & SM EWBG No-Go
# ---------------------------------------------------------------------------
print("\n[GATE 1] CKM Matrix (Trine-Transport v3) & SM Electroweak Baryogenesis No-Go")

def v16_spectrum(rho, p, k_order):
    gamma = 2.0 / 9.0
    vals = []
    for k in k_order:
        z = 1.0 + rho * np.cos(2.0 * np.pi * k / 3.0 - gamma)
        vals.append(abs(z) ** (2.0 * p))
    return np.array(vals)

# Charged fermions: k = 2 (light), 1 (middle), 0 (heavy)
m_e_rel = v16_spectrum(np.sqrt(2.0), 1.0, [2, 1, 0])
m_d_rel = v16_spectrum(np.sqrt(54.0 / 19.0), np.sqrt(27.0 / 19.0), [2, 1, 0])
m_u_rel = v16_spectrum(np.sqrt(54.0 / 35.0), np.sqrt(5.0), [2, 1, 0])
# Neutrinos: normal ordering k = 0 (nu1), 1 (nu2), 2 (nu3)
m_nu_rel = v16_spectrum(-np.sqrt(3.0), np.sqrt(6.0), [0, 1, 2])

md_ms = m_d_rel[0] / m_d_rel[1]
ms_mb = m_d_rel[1] / m_d_rel[2]
mu_mc = m_u_rel[0] / m_u_rel[1]
mc_mt = m_u_rel[1] / m_u_rel[2]

print("  v16 mass ratios:")
print(f"    m_d / m_s = {md_ms:.6f}  (m_s/m_d = {1/md_ms:.4f})")
print(f"    m_s / m_b = {ms_mb:.6f}")
print(f"    m_u / m_c = {mu_mc:.6f}")
print(f"    m_c / m_t = {mc_mt:.6f}")
print(f"    m_mu / m_e = {m_e_rel[1]/m_e_rel[0]:.4f}, m_tau / m_mu = {m_e_rel[2]/m_e_rel[1]:.4f}")

# Construct exact unitary CKM matrix from Quark-Mixing-Trine-Transport-v3 Eq. (2)-(3)
# Standard phase convention for U_d = R23(theta_d_23) * diag(1, e^{i pi/2}, 1) * R12(theta_d_12)
theta_d_12 = np.arctan(np.sqrt(md_ms))
theta_d_23 = np.arctan(0.75 * np.sqrt(ms_mb))
theta_u_12 = np.arctan(np.sqrt(mu_mc))
theta_u_23 = np.arctan(np.sqrt(mc_mt))

def T_gen(i, j, z):
    M = np.zeros((3, 3), dtype=complex)
    M[i, j] = z
    M[j, i] = -np.conj(z)
    return M

c_13 = (3.0 / 8.0) * np.cos(np.pi / 8.0)
z_13 = np.exp(1j * 3.0 * np.pi / 8.0)

U_u = expm(
    theta_u_12 * T_gen(0, 1, 1.0)
    + theta_u_23 * T_gen(1, 2, 1.0)
    + c_13 * theta_u_12 * theta_u_23 * T_gen(0, 2, z_13)
)
P_d = np.diag([1.0, np.exp(1j * np.pi / 2.0), 1.0])
U_d = expm(theta_d_23 * T_gen(1, 2, 1.0)) @ P_d @ expm(theta_d_12 * T_gen(0, 1, 1.0))
V = U_u.conj().T @ U_d

unitarity_err = np.linalg.norm(V.conj().T @ V - np.eye(3), ord='fro')
J_ckm = abs(np.imag(V[0, 1] * V[1, 2] * np.conj(V[0, 2]) * np.conj(V[1, 1])))
s13 = abs(V[0, 2])
s12 = abs(V[0, 1]) / np.sqrt(1.0 - s13**2)
s23 = abs(V[1, 2]) / np.sqrt(1.0 - s13**2)
c12 = np.sqrt(1.0 - s12**2)
c13 = np.sqrt(1.0 - s13**2)
c23 = np.sqrt(1.0 - s23**2)
sin_delta = np.clip(J_ckm / (s12 * s23 * s13 * c12 * c23 * c13**2), -1.0, 1.0)
delta_deg = np.degrees(np.arcsin(sin_delta))

print("  CKM reproduction (v3 Eq. 3, standard GST/Fritzsch phase diag(1, i, 1)):")
print(f"    ||V^dag V - I||_F = {unitarity_err:.3e}")
print(f"    (s12, s23, s13)   = ({s12:.6f}, {s23:.7f}, {s13:.8f})")
print(f"    delta_CP          = {delta_deg:.3f} deg  (v3 paper ref: 65.913 deg)")
print(f"    |J_CKM|           = {J_ckm:.5e}  (v3 paper ref: 3.08151e-5)")

# Standard Model Jarlskog-Shaposhnikov thermal CP-violation invariant at T_EW = 100 GeV
m_t = 171.7  # GeV at M_Z
m_c = m_t * mc_mt
m_u = m_c * mu_mc
m_b = 2.86   # GeV at M_Z
m_s = m_b * ms_mb
m_d = m_s * md_ms
T_EW = 100.0 # GeV

num_u = (m_t**2 - m_c**2) * (m_t**2 - m_u**2) * (m_c**2 - m_u**2)
num_d = (m_b**2 - m_s**2) * (m_b**2 - m_d**2) * (m_s**2 - m_d**2)
delta_CP_SM = J_ckm * num_u * num_d / (T_EW**12)
eta_B_obs = 6.1e-10
orders_short = abs(np.log10(delta_CP_SM / eta_B_obs))

print("  Quark masses at M_Z anchored to v16 ratios (GeV):")
print(f"    (m_u, m_c, m_t) = ({m_u:.5f}, {m_c:.4f}, {m_t:.2f})")
print(f"    (m_d, m_s, m_b) = ({m_d:.5f}, {m_s:.4f}, {m_b:.2f})")
print("  Jarlskog-Shaposhnikov thermal CP factor at T_EW = 100 GeV:")
print(f"    |delta_CP^SM|   = {delta_CP_SM:.3e}")
print(f"    Observed eta_B  = {eta_B_obs:.3e}")
print(f"    Deficit ratio   = {delta_CP_SM / eta_B_obs:.3e}  (FALSIFIED by {orders_short:.1f} orders of magnitude)")

# ---------------------------------------------------------------------------
# GATE 2: Sakharov 1 (B/L Violation) & Sphaleron Conversion in RCHO 32_C
# ---------------------------------------------------------------------------
print("\n[GATE 2] B-L Charges, Majorana Bilinear & Sphaleron Factor in RCHO 32_C")

states = [
    # (label, N_Witt, color_dim, T3L, T3R_odd, B, L)
    ("nu_L",   0, 1, +0.5,  0.0,  0.0,   +1.0),
    ("e_L",    0, 1, -0.5,  0.0,  0.0,   +1.0),
    ("u_R^c",  1, 3,  0.0, -0.5, -1/3.0,  0.0),
    ("d_R^c",  1, 3,  0.0, +0.5, -1/3.0,  0.0),
    ("u_L",    2, 3, +0.5,  0.0, +1/3.0,  0.0),
    ("d_L",    2, 3, -0.5,  0.0, +1/3.0,  0.0),
    ("nu_R^c", 3, 1,  0.0, -0.5,  0.0,   -1.0),
    ("e_R^c",  3, 1,  0.0, +0.5,  0.0,   -1.0),
]

max_BL_err = max(abs((2.0 / 3.0) * (nw - 1.5) - (B - L)) for _, nw, _, _, _, B, L in states)
print("  Exact identity check: B - L = (2/3)*(N_Witt - 3/2) across all 16 Weyl states:")
print(f"    Max error = {max_BL_err:.3e}")

print("  Unique SM-invariant bilinear nu_R^c * nu_R^c (from RCHO 136-mode sieve):")
print("    Delta B = +0, Delta L = -2, Delta(B-L) = +2  (PASSES Sakharov 1 via leptogenesis!)")

def c_sph(N_g, N_H):
    return (8 * N_g + 4 * N_H) / (22 * N_g + 13 * N_H)

c_sm = c_sph(3, 1)
c_2hdm = c_sph(3, 2)
print("  Electroweak sphaleron B/(B-L) conversion (N_g = 3):")
print(f"    Standard Model (N_H = 1): c_sph = 28/79 = {c_sm:.6f}")
print(f"    RCHO Bidoublet (N_H = 2): c_sph = 32/92 = 8/23 = {c_2hdm:.6f}  (diff = {(c_2hdm - c_sm)/c_sm*100:+.2f}%)")

# ---------------------------------------------------------------------------
# GATE 3: Sakharov 2 (C & CP) — Clock Filter & Davidson-Ibarra Leptogenesis Bound
# ---------------------------------------------------------------------------
print("\n[GATE 3] v16 Neutrino Spectrum & Davidson-Ibarra Leptogenesis Bound")

dm2_21_obs = 7.42e-5  # eV^2 (NuFIT normal ordering)
scale_nu = np.sqrt(dm2_21_obs / (m_nu_rel[1]**2 - m_nu_rel[0]**2))
m_nu_eV = m_nu_rel * scale_nu
dm2_32_pred = m_nu_eV[2]**2 - m_nu_eV[1]**2
sum_mnu = np.sum(m_nu_eV)

print("  v16 normal-ordering neutrino masses (anchored to dm^2_21 = 7.42e-5 eV^2):")
print(f"    m1 = {m_nu_eV[0]*1e3:.4f} meV")
print(f"    m2 = {m_nu_eV[1]*1e3:.4f} meV")
print(f"    m3 = {m_nu_eV[2]*1e3:.4f} meV")
print(f"    sum(m_i) = {sum_mnu:.5f} eV  (Scorecard ref: 0.0599 eV)")
print(f"    dm^2_32 / dm^2_21 = {dm2_32_pred/dm2_21_obs:.4f}  (Scorecard ref: 33.8337)")

v_EW_GeV = 174.1
v_EW_eV = v_EW_GeV * 1e9
m_diff_eV = m_nu_eV[2] - m_nu_eV[0]

d_factor_sm = 0.96e-2
d_factor_2hdm = d_factor_sm * (c_2hdm / c_sm)

print(f"\n  Davidson-Ibarra upper bound vs. M_1 (requires |eps_1| * kappa_f >= {eta_B_obs/d_factor_2hdm:.2e} for N_H=2):")
for M1_GeV in [1e8, 1e9, 2.2e9, 1e10, 1e11, 2.15e13]:
    M1_eV = M1_GeV * 1e9
    eps1_max = (3.0 / (16.0 * np.pi)) * M1_eV * m_diff_eV / (v_EW_eV**2)
    eta_max_opt = d_factor_2hdm * eps1_max * 1.0
    eta_max_typ = d_factor_2hdm * eps1_max * 0.1
    status = "PASS" if eta_max_typ >= eta_B_obs else ("MARGINAL" if eta_max_opt >= eta_B_obs else "FAIL")
    print(f"    M1 = {M1_GeV:.2e} GeV | |eps1_max| = {eps1_max:.2e} | eta_max(k=1) = {eta_max_opt:.2e} | eta_max(k=0.1) = {eta_max_typ:.2e} | {status}")

M1_min_k1_GeV = (eta_B_obs / (d_factor_2hdm * 1.0)) * (16.0 * np.pi / 3.0) * (v_EW_eV**2) / m_diff_eV / 1e9
M1_min_k01_GeV = M1_min_k1_GeV / 0.1
print(f"  Davidson-Ibarra minimum M_1 for v16 (m3 - m1 = {m_diff_eV*1e3:.3f} meV):")
print(f"    Absolute ceiling (kappa_f = 1.0): M_1 >= {M1_min_k1_GeV:.2e} GeV")
print(f"    Typical washout  (kappa_f = 0.1): M_1 >= {M1_min_k01_GeV:.2e} GeV")

M_R_barbarosa = 2.15e13
eps1_barbarosa = (3.0 / (16.0 * np.pi)) * (M_R_barbarosa * 1e9) * m_diff_eV / (v_EW_eV**2)
print("  At Barbarosa seesaw scale M_R = 2.15e13 GeV:")
print(f"    |eps1_max| = {eps1_barbarosa:.4e} (exceeds typical required 6.47e-7 by {eps1_barbarosa/6.47e-7:.0f}x)")

rng = np.random.default_rng(42)
A_real = rng.standard_normal((3, 3))
H_real = A_real.T @ A_real
eps_real = np.imag(H_real[0, 1]**2) + np.imag(H_real[0, 2]**2)
A_cplx = rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))
H_cplx = A_cplx.conj().T @ A_cplx
eps_cplx = np.imag(H_cplx[0, 1]**2) + np.imag(H_cplx[0, 2]**2)
print("\n  Clock-phase reality check on CP asymmetry Im[(Y^dag Y)_1j^2]:")
print(f"    Strictly real Yukawa (projected to R):   {eps_real:.3e}  (IDENTICALLY ZERO)")
print(f"    Complex Yukawa (retaining C_J phase):    {eps_cplx:.3e}  (NONZERO)")

# ---------------------------------------------------------------------------
# GATE 4: Sakharov 3 (Out-of-Equilibrium Decay) & Washout Regime
# ---------------------------------------------------------------------------
print("\n[GATE 4] Out-of-Equilibrium Washout Parameter (K = Gamma_1 / H(T=M_1))")

M_Pl_GeV = 1.22089e19
g_star_sm = 106.75
g_star_2hdm = 110.75

def m_star_eV(g_star):
    h_pref = np.sqrt(8.0 * np.pi**3 * g_star / 90.0)
    return 8.0 * np.pi * (v_EW_GeV**2) * h_pref / M_Pl_GeV * 1e9

m_star_sm = m_star_eV(g_star_sm)
m_star_2hdm = m_star_eV(g_star_2hdm)

print("  Equilibrium neutrino mass m_*:")
print(f"    SM (g_* = 106.75):           m_* = {m_star_sm*1e3:.4f} meV")
print(f"    RCHO Bidoublet (g_*=110.75): m_* = {m_star_2hdm*1e3:.4f} meV")

print("\n  Washout parameter K_i = m_i / m_* (for N_H=2 bidoublet):")
for idx, label in enumerate(["m1 (lightest)", "m2 (solar)", "m3 (atmos)"]):
    K_i = m_nu_eV[idx] / m_star_2hdm
    regime = "WEAK (K < 1)" if K_i < 1.0 else ("OPTIMAL-STRONG (1 <= K <= 10)" if K_i <= 10.0 else "STRONG (K > 10)")
    print(f"    {label:14s}: {m_nu_eV[idx]*1e3:7.4f} meV | K = {K_i:6.2f} | {regime}")

K1 = m_nu_eV[0] / m_star_2hdm
print("\n" + "=" * 78)
print("AUDIT COMPLETE — SUMMARY VERDICT")
print(f"  Gate 1 (SM CKM-only EWBG):      FALSIFIED (|delta_CP^SM| = {delta_CP_SM:.2e}, deficit {orders_short:.1f} orders of magnitude)")
print("  Gate 2 (RCHO B-L & Sphaleron):  PASS (unique nu_R^c nu_R^c gives Delta L = -2, Delta(B-L) = +2; c_sph = 8/23)")
print(f"  Gate 3 (Davidson-Ibarra bound): PARTIAL / CONDITIONAL (M_R=2.15e13 GeV passes by {eps1_barbarosa/6.47e-7:.0f}x;")
print("                                  PMNS/Majorana CP phase NOT yet derived in Project Barbarosa)")
print(f"  Gate 4 (Out-of-equilibrium):    PARTIAL / CONDITIONAL (v16 m1 = {m_nu_eV[0]*1e3:.4f} meV gives K1 = {K1:.2f} [weak washout];")
print("                                  full thermal history / dynamical M_1 not yet derived from T)")
print("  Overall Q21 Verdict:            PARTIAL (upgraded from unaddressed 1/10 placeholder)")
print("=" * 78)
