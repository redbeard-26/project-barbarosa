# Electromagnetism–gravity relation, loop phase and ratio test — source notes

[Q13](../questions/Q13.md) · [Q14](../questions/Q14.md)

**Status:** user-supplied research note, modified 2026-12-30T16:51:38.296Z. Results below are source-reported and not independently executed or verified here. The [original EM benchmark](../../experiments/em_gravity_ratio_test.py) and [new Rayleigh benchmark](../../experiments/rayleigh_unified_em_gravity_test.py) are imported verbatim; see the static audit in the bridge note. The group decomposition should carry the common central Z₂ identification; phase invariance is kinematics, not electromagnetism itself. In the equal-step triangle, η=g²/d and the cross term divided by g² scales as O(g), while the watch drain scales O(g²); their ratio is a comparison of differently defined toy observables, not a derived physical force ratio. Zero signed sums in assumed neutral configurations, diagonal dominance, and cosmic extrapolation do not derive the fine-structure constant or a universal acceleration law. Require common normalization, charge/phase dynamics, reference-model and finite-size controls, and independently run outputs.

See also the [mass-spacetime bridge](2026-12-30-mass-spacetime-bridge.md). For identical charges qe and masses m, the classical force ratio is q²α(M_Planck/m)²; ratios at Planck mass or for free confined/unstable quarks are formal comparisons, not direct experiments. A mass-ratio fit plus an assumed cosmic dilution does not derive G_N, α or absolute masses.

## Source text (working proposal; claims not verified here)

Date: December 30, 2026
Workspace: Project Barbarosa — Emergent Spacetime Research Notes
1. Executive Summary
In classical 5D Kaluza–Klein theory, electromagnetism emerges alongside gravity by attaching a compact circular 5th spatial dimension (S¹) at every point of 4D spacetime: local shifts around the circle act as U(1) gauge transformations, spatial twist of the circle becomes the electromagnetic field strength, and clockwise versus counterclockwise momentum around the circle becomes quantized positive or negative electric charge.


In the 2×2 Hermitian relational state architecture (H₂(ℂ) / 4-wire switchboard ℂ⁴), an equivalent U(1) circle is already present inside the algebra without adding a 5th spatial dimension. A single 2-component complex chord ψ ∈ ℂ² carries 4 real parameters, whereas the rank-1 flash jump Δ = ψψ† uses only 3 real parameters (distance 2R and the 2D sky ratio ψ₀/ψ₁). The unused 4th parameter—the unit-modulus overall complex phase ψ → exp(iθ)ψ—drops out of 2-party distance echoes but survives as a gauge-invariant holonomy Φ_ABC around closed 3-particle triangles (A → B → C → A).


Numerical falsification tests run in Python (em_gravity_ratio_test.py) confirm three structural results:


* Zero private-phase leakage (0.00e+00 drift) under ±39,000 radian shifts of private phase origins, paired with an exact Lorentz-like sign flip across charge sign (q = +1 vs. -1) and traversal direction (outbound A → B vs. return B → A), while neutral probes (q = 0) experience only the unsigned gravitational watch drain.
* Coupling-order separation: in weak multi-path interference, the U(1) loop-phase deflection enters at first order O(g) while neutral watch-stiffness drain enters at second order O(g²), opening a 20,000× ratio at bare step coupling g = 10⁻⁴.
* Cosmic crowd-stiffness dilution (Mach–Sciama denominator): across an all-to-all network of N = 300 to 2,400 particles computed strictly from 2×2 determinants μ_ij = √(-det(X_i - X_j)), all-positive gravitational background loading grows nearly linearly with particle count (scaling exponent 0.952 vs. analytic linear target 1.000 at fixed horizon, reaching 788.6× single-pair pull at N = 2,400), whereas an overall neutral signed-winding sea paired into bound neutral dipoles cancels to 0.01×–0.15×. Extrapolated to cosmic horizon scales (N ~ 10⁸⁰ particles across R_H / l₀ ~ 10⁴⁰), cosmic watch-stiffness loading naturally supplies an O(10⁴⁰) suppression denominator on gravity that cancels out of electromagnetism.
2. Algebraic Origin: Kaluza–Klein Without a 5th Spatial Circle
2.1 Decomposition of the 2-Channel Frame Group GL(2, ℂ)
Each particle's local 2-channel frame freedom GL(2, ℂ) splits cleanly into three commuting/factor pieces:


* SL(2, ℂ) (6 real parameters): Spatial SU(2) rotations and H₂⁺(ℂ) Lorentz boosts. Tilting SL(2, ℂ) across the network curves spatial triangles.
* ℝ⁺ (1 real parameter): Positive watch-rate scale factor, governing gravitational time dilation and trace-reversed (adjugate) Shapiro echo delay.
* U(1) (1 real parameter): Overall unit-norm complex phase circle exp(iθ)I₂, residing in the Stage 1 octonion clock plane ℂ_J = span{1, J} (where J² = -1).


Because exp(iθ) has unit norm (|exp(iθ)| = 1) inside a norm-preserving division algebra, this relational U(1) fiber avoids the classic geometric Kaluza–Klein "stretchy 5th circle" (radion) instability to the extent that ℝ⁺ scale calibration remains locked to local watch degree stiffness
.
2.2 Why 2-Party Echoes Miss EM While 3-Party Triangles Detect It
* Two-party round-trip echo (A → B → A): If the directed link A → B rotates chord phase by exp(+i φ_AB), the conjugate return leg B → A rotates by exp(-i φ_AB). Outbound and return phases cancel identically (φ_AB - φ_AB = 0), and any one-way phase offset can be absorbed into Bob's private phase zero-point θ_B.
* Three-party closed loop (A → B → C → A): Shifting private phase zero-points (θ_A, θ_B, θ_C) shifts individual link phases by φ_ij → φ_ij + (θ_j - θ_i), which cancels identically around a closed triangle:


(θ_B - θ_A) + (θ_C - θ_B) + (θ_A - θ_C) = 0


Meanwhile, the net loop phase Φ_ABC = φ_AB + φ_BC + φ_CA is gauge-invariant (matching the cubic invariant 2 Re(x_AB y_BC z_CA) in a 3×3 Hermitian positivity block Q_ABC ≥ 0).


* Spatial vs. watch-time loops: A phase twist Φ_ABC across a spatial triangle (A, B, C) acts like magnetic flux (deflecting outbound and return probes in opposite directions), whereas steady phase winding exp(i q_B ω₀ τ_B) on a charged partner's watch encloses a phase proportional to q_A q_B δτ around a watch-time rectangle, producing velocity-independent electric attraction and repulsion.
3. Worked 3-Node Loop-Phase Derivation (Lorentz-Force Sign Rule)
Consider Alice (A), Bob (B), and bystander Charlie (C) with direct bare couplings g_AB, g_AC, g_CB > 0, Charlie stiffness d_C, and link phases summing to Φ_ABC = φ_AB + φ_BC + φ_CA. For a probe of integer phase-winding charge q ∈ {-1, 0, +1}:


1. Diagonal Watch Drain (Gravity): On the round-trip self-tie A → C → A, exp(+i q φ_AC) × exp(-i q φ_AC) = 1. Every probe—positive, negative, or neutral—suffers the same positive watch-stiffness drain ε_grav = g_AC² / d_C toward C.
2. Off-Diagonal Bridge Interference (Electromagnetism): With causal quarter-cycle response (+i from clock generator J² = -1) across C, combining the direct A → B amplitude with the mediated A → C → B amplitude (η = g_AC g_CB / d_C) gives:


g_AB^eff = exp(i q φ_AB) × [ g_AB + i η exp(-i q Φ_ABC) ]


Taking the squared magnitude yields:


|g_AB^eff|² = g_AB² + η² + 2 g_AB η sin(q Φ_ABC)


Reversing travel direction from B → A reverses triangle orientation (Φ_BAC = -Φ_ABC), flipping the sign of sin(q Φ_ABC) just like the magnetic Lorentz cross product q (v × B), while leaving the gravitational drain +g_AC² / d_C unchanged.
4. Three Candidate Mechanisms for the ~10⁴² EM-to-Gravity Strength Ratio
No established physical theory has a consensus derivation of the ~10⁴² ratio between electric and gravitational forces on two electrons, so these mechanisms remain explicitly conjectural hypotheses to test against falsification gates:


* Hypothesis A — Cosmic Crowd-Stiffness Dilution (Mach–Sciama Denominator): Maintaining positivity (L > 0) across an all-to-all coupled network requires balancing each node's baseline stiffness against its total coupling to the network. Because mass/watch-stiffness loads are strictly positive (m_k > 0 for all N particles), every particle's watch baseline is stiffened by the cumulative 1/μ potential of the entire causal horizon: Φ_bg^grav ~ ∑ (l₀ / μ_ik) ~ N (l₀ / R_H). As formulated in Sciama's 1953 inertial-induction model, a single partner's fractional gravitational perturbation must pull against that cosmic denominator:


ε_grav ~ (l₀ / μ_AB) / (1 + Φ_bg^grav) ~ R_H / (N μ_AB)


For N ~ 10⁸⁰ particles and R_H / l₀ ~ 10⁴⁰, Φ_bg^grav ~ 10⁴⁰ automatically suppresses single-particle gravity by ~10⁻⁴⁰. By contrast, U(1) phase windings carry opposite signs (q_k = ±1) in an overall neutral universe, so the cosmic background sum cancels out—especially once charges bind into local neutral dipoles—leaving pairwise U(1) phase twists undiluted by N.


* Hypothesis B — First-Order O(g) vs. Second-Order O(g²) Residual: In |g_AB^eff|² = g_AB² + 2 g_AB η sin(q Φ_ABC) + η², EM deflection enters linearly at O(η) via coherent cross-interference, whereas phase-averaged neutral gravity survives only in quadratic O(η²) and -g_AC²/d_C residuals.
* Hypothesis C — Topological Unit Winding vs. Fractional Counter Load: Charged excitations wind an integer topological multiple (q = ±1 full 2π phase turn per cycle), whereas localized soliton rest mass may load only a tiny fraction (m_e / M_Planck ~ 4 × 10⁻²³) of single-channel stiffness saturation.
5. Numerical Falsification Suite & Results (em_gravity_ratio_test.py)
All multi-node tests were executed using strictly short-range Gaussian bare couplings G_ij = κ exp(-μ_ij² / (2 l₀²)) computed solely from 2×2 matrix determinants μ_ij = √(-det(X_i - X_j)), with no spatial vector norms or built-in 1/r laws.
5.1 Test 1 — 3-Node U(1) Phase Firewall & Lorentz Sign Table
Parameters: g_AB = 0.50, g_AC = g_CB = 0.30, d_C = 1.00 (η = 0.09), link phases summing to Φ_ABC = +π/2.
Private phase gauge check: shifting (θ_A, θ_B, θ_C) = (+8142.7, -39104.2, +12991.5) produced 0.00e+00 drift in both |g_AB^eff|² and gravitational drain.


| Probe Charge & Direction | Net EM Weight Shift (Δ|g_eff|²) | Gravitational Watch Drain | Qualitative Deflection |
| :--- | :--- | :--- | :--- |
| Neutral (q = 0), Outbound A → B | +0.00000 | +0.09000 | Zero EM shift; pulled toward C by gravity |
| Neutral (q = 0), Return B → A | +0.00000 | +0.09000 | Zero EM shift; pulled toward C by gravity |
| Positive (q = +1), Outbound A → B | +0.09000 | +0.09000 | Reinforced toward C's side (+North) |
| Positive (q = +1), Return B → A | -0.09000 | +0.09000 | Suppressed away from C's side (-South) |
| Negative (q = -1), Outbound A → B | -0.09000 | +0.09000 | Opposite to q = +1 (-South) |
| Negative (q = -1), Return B → A | +0.09000 | +0.09000 | Flips on return leg (+North) |
5.2 Test 2 — Weak-Coupling Order Separation (Hypothesis B)
Scaling all bare link couplings down together (g_AB = g_AC = g_CB = g_step, d_C = 1.0, Φ_ABC = +π/2) compares the fractional EM link deflection Δ|g_eff|² / g_AB² against the fractional gravitational watch drain g_AC² / d_C:


Bare Step Coupling (g_step)
	Fractional EM Link Shift
	Fractional Grav Watch Drain
	Single-Triangle EM / Grav Ratio
	1.0e-01
	2.0000e-01
	1.0000e-02
	20.00×
	1.0e-02
	2.0000e-02
	1.0000e-04
	200.00×
	1.0e-03
	2.0000e-03
	1.0000e-06
	2,000.00×
	1.0e-04
	2.0000e-04
	1.0000e-08
	20,000.00×
	5.3 Test 3 — All-to-All Crowd-Stiffness Dilution Across N (Hypothesis A)
A source-probe test pair fixed at algebraic mismatch μ_SP = 2.0 was embedded inside a sea of N random traceless 2×2 Hermitian states (bare Gaussian width l₀ = 1.35, κ = 0.15, degree-balanced operator L_bal > 0). To eliminate arbitrary discrete grid prefactors, we measured the dimensionless ratio of total background potential from the N-particle sea to the single-particle pair potential (Φ_bg / G_SP) across three background states: (1) all-positive mass load (m_k = +1), (2) unbound random neutral plasma (half +1, half -1), and (3) locally bound neutral dipoles (+1/-1 pairs separated by δμ = 0.05).


Fixed-Horizon Sweep (R_H = 6.0):


Crowd Size (N)
	All-Positive Grav Bg / Pair
	Mean Signed EM Bg / Pair
	Unbound Plasma RMS |EM| / Pair
	Bound-Dipole |EM| / Pair
	300
	110.5×
	-0.11×
	4.3×
	0.12×
	600
	186.2×
	+1.26×
	3.8×
	0.01×
	1,200
	375.8×
	+3.17×
	7.9×
	0.15×
	2,400
	788.6×
	+0.50×
	10.9×
	0.03×
	

* Fixed-horizon scaling exponent: d(ln[Grav_Bg / Pair]) / d(ln N) = 0.952, closely tracking the analytic Mach–Sciama linear law Φ_bg / G_pair ∝ N / R_H (target exponent 1.000). At N = 2,400, the gravitational cosmic background load exceeds a single partner's pull by 788.6×, while the bound-dipole neutral EM background remains 0.03× (a >25,000× background-loading asymmetry already at N = 2,400).
* Constant-density expanding-horizon check (R_H ∝ N^(1/3), R_H = 4.20 → 8.40): Grav_Bg / Pair climbs from 169.7× (N = 300) to 401.0× (N = 2,400) with finite-size exponent 0.412 (approaching the continuum N / R_H ∝ N^(2/3) ≈ 0.667 asymptotic slope once R_H ≫ l₀).
* Screening sensitivity caveat: An auxiliary control run verified that if an artificial interior Yukawa mass floor (m² > 0 on bulk nodes) is added to L_bal, gravitational horizon accumulation saturates at the screening length ξ ~ √(D / m²) (exponent dropping to ~0.11). Thus, Hypothesis A requires the watch-stiffness operator to be strictly massless (degree-balanced in the bulk, anchored only at the causal horizon boundary).
6. Open Boundaries & Next Falsification Steps
1. Deriving Machian Stiffness Normalization From One Unified Operator: Test 3 confirms that the cosmic background-to-pair load ratio Φ_bg^grav / G_pair grows linearly with N / R_H while neutral EM cancels, but connecting that ratio to observed accelerations still assumes that fractional watch rates normalize against total cosmic load (1 + Φ_bg^grav) whereas U(1) phase holonomies live on the unstretched unit circle |exp(iθ)| = 1. Open Boundary #1 is now partially resolved at the discrete network level by adapting v16 Appendix A.6 (Eq. 54) into a single branch-free Rayleigh action across ℂ_J = span{1, J} (see Section 8 and rayleigh_unified_em_gravity_test.py), narrowing the remaining open theoretical question to whether first-principles vertex exchange selects linear singlet stiffness (p = 1, Compton overlap grain l₀ ~ λ_p) or literal quadratic singlet norm (p = 2, self-consistent Planck grain l₀ = √(λ_p R_H / N)).
2. Watch-Time Electric Loop & Coulomb 1/R Dynamics: Extend the static spatial triangle Φ_ABC test to dynamic watch-winding histories exp(i q_A ω₀ τ_A) to verify that stationary-phase echo trajectories reproduce both electrostatic Coulomb attraction/repulsion and full Maxwell radiation waves.
3. Fine-Structure Constant (α ≈ 1/137) & Radion Locking: Determine what sets the bare U(1) coupling normalization α once cosmic N-dilution drops out, and verify that the ℝ⁺ scale slot of GL(2, ℂ) stays rigidly tied to watch degree balance so no Brans–Dicke / radion scalar leakage violates the Cassini |γ_PPN - 1| < 2.3 × 10⁻⁵ bound.


7. Connection to Fermion Mass Ratios (v16) & Mass-Dependence of EM / Gravity
Because F_EM / F_grav = (k_e e²) / (G_N m²) = α (M_Planck / m)², the quoted ~4.17 × 10⁴² gap is specific to two electrons rather than a mass-independent constant of nature. Replacing electrons with heavier charged particles shrinks the ratio by orders of magnitude—dropping ~42,750× for two muons (≈ 9.75 × 10³⁷), ~3.37 million× for two protons (≈ 1.24 × 10³⁶), ~12.1 million× for two taus (≈ 3.45 × 10³⁵), and >10¹¹× for two top quarks (≈ 1.6 × 10³¹), before inverting to α ≈ 0.0073 at m = M_Planck.


Particle Pair
	Rest Mass (m)
	F_EM / F_grav Ratio
	Relative Drop vs. Electron Pair
	Electron (e⁻)
	0.511 MeV/c²
	4.17 × 10⁴²
	1.0×
	Muon (μ⁻)
	105.66 MeV/c²
	9.75 × 10³⁷
	~42,750×
	Proton (p⁺)
	938.27 MeV/c²
	1.24 × 10³⁶
	~3.37 million×
	Tau (τ⁻)
	1,776.86 MeV/c²
	3.45 × 10³⁵
	~12.1 million×
	Top Quark (t)
	172.76 GeV/c²
	1.6 × 10³¹
	>10¹¹×
	Planck Mass (M_Planck)
	1.22 × 10¹⁹ GeV/c²
	α ≈ 0.0073
	Inverted (< 1)
	

Cross-referencing this note with Three-Family Fermion Mass Ratios from a Closed-Wave Algebraic Model (16).pdf (detailed in Fermion Mass Ratios (v16) & Emergent Spacetime–EM/Gravity Connections) sharpens Hypothesis A and Hypothesis C into two distinct, non-overlapping factors:
* Common cosmic scale suppression (Hypothesis A): Because all generations inhabit the same causal horizon, the cosmic watch-stiffness denominator (1 + Φ_bg^grav ~ N l₀ / R_H) divides every particle's gravitational pull equally—explaining why the bare sector scales M_f sit far below M_Planck while canceling out of intra-family ratios m_μ / m_e.
* Intra-family interference suppression (v16 closed-wave spectrum): While U(1) electric charge stays locked at integer winding q = -1 across e, μ, and τ, v16's C₃ circulant operator Z_e = I + (√2 / 2)(exp(-2i/9)S + exp(2i/9)S†) places the electron (k = 2) right beside a destructive-interference node (z_e,2 = 0.04033 → z_e,2² ≈ 0.001627 vs. muon 0.3367 and tau 5.6617), accounting for the 42,750× gravitational jump from electrons to muons.
* Rayleigh variational template for Open Boundary #1: Section 3.3 and Appendix A.6 (Eq. 54) of v16 select p_f² via a constrained Rayleigh quotient that divides by the invariant singlet background norm ‖Π₀ Z_f‖² whenever Π₀ ≠ 0 (1 ⊕ 8 sectors) and switches to undiluted rotational trace stiffness κ_f whenever Π₀ = 0 (6 and 8 sectors)—providing a direct algebraic prototype for normalizing gravity against (1 + Φ_bg^grav) while keeping neutral U(1) electromagnetism undiluted. Also note the structural guardrail that Stage 1's octonion stabilizer Stab_G₂(J) = SU(3)_color on w ⊥ ℂ_J must remain distinct from Baez's E₇ centralizer SU(3)_family so colorless leptons carry no color excitations.
* Code reference: em_gravity_ratio_test.py.
8. Unified ℂ_J Rayleigh Variational Action & 4-Gate Numerical Results
Open Boundary #1 is addressed at the discrete network level by formulating a branch-free quadratic action across the real watch-dilatation axis (1) and imaginary U(1) phase axis (J) of ℂ_J = span{1, J} on the unit-grain calibrated degree-balanced network Laplacian L̂:


M_c[Y_c^(0)] = κ_rot + |Ȳ_c^(0)|^p,   Y_c^(0) = L̂⁻¹ s_c,   Ȳ_c^(0) = (1/N) 1_Nᵀ Y_c^(0)
S_eff[δσ, δθ] = ½ ∑_(c ∈ {1, J}) M_c[Y_c^(0)] (δu_c)ᵀ L̂ (δu_c) - ∑_a (μ_a δσ_a - q_a δθ_a)


Here δu₁ = δσ represents watch-rate perturbations (gravity) and δu_J = δθ represents U(1) phase perturbations (electromagnetism). The results across the 4 falsification gates implemented in rayleigh_unified_em_gravity_test.py confirm:


* Gates 1 & 2 — Automatic Zero-Branch Switching & Fermion Mass Ratios: At N = 1,600, all-positive mass loads accumulate a macroscopic uniform singlet background Π₀(Y_1) = +239.26, while neutral signed-phase winding cancels to a microscopic noise floor Π₀(Y_J) = +0.0085. The action automatically branches to the singlet-diluted regime for gravity while reverting to bare rotational stiffness κ_rot for electromagnetism without any manual piecewise conditional. Integrating v16 closed-wave spectral loads z_(e,k)² directly reproduces the observed generational hierarchy: a 42,754.0× drop from electrons to muons and a 12,092,817.3× drop to taus.
* Gate 3 — N-Sweep Scaling & Cosmic Dilution Fork: Sweeping network crowd size N across a fixed causal horizon evaluates the scaling exponent of the effective gravitational denominator M_grav / M_EM for linear singlet stiffness (p = 1) versus quadratic singlet norm (p = 2):


Crowd Size (N)
	p = 1 Singlet Mean |Ȳ₁|
	p = 1 Dilution Ratio (M_grav / M_EM)
	p = 2 Singlet Norm |Ȳ₁|²
	p = 2 Dilution Ratio (M_grav / M_EM)
	300
	39.28
	40.28×
	1,542.9
	1,598.8×
	600
	81.45
	82.45×
	6,634.1
	6,889.3×
	1,200
	177.10
	178.10×
	31,364.4
	32,548.2×
	2,400
	361.12
	362.12×
	130,407.7
	136,943.1×
	

The numerical sweep yields scaling exponents d(ln M_grav) / d(ln N) = 1.036 for p = 1 and 2.102 for p = 2. When extrapolated to cosmological horizon parameters (N_baryons ~ 10⁸⁰, R_H ≈ 1.37 × 10²⁶ m), this exposes an explicit theoretical fork:


* Linear Singlet Stiffness (p = 1): Matches the two-proton ratio F_EM / F_grav(p, p) ≈ 1.1 × 10³⁶ directly with the proton Compton grain l₀ = λ_p ≈ 2.10 × 10⁻¹⁶ m via N l₀ / R_H ≈ 1.23 × 10³⁸.
* Quadratic Singlet Norm (p = 2): Matches (N l₀ / R_H)² ≈ 1.39 × 10³⁸ when the network grain l₀ sits precisely at the self-consistent Planck fixed point l₀ = √(λ_p R_H / N) ≈ 1.7 × 10⁻³⁵ m.
* Gate 4 — Premise P5 Z₂ Conjugation Parity (C: J → -J): Under charge conjugation C: J → -J, the real watch axis (1) is even while the phase axis (J) is odd. When a non-zero off-diagonal channel mixing c = 10⁻⁴ is artificially introduced into the 2×2 metric over span{1, J}, a purely neutral test mass acquires a spurious effective electric charge |q_eff / μ_S| = 5.257e-06 (in contrast to exactly 0.000e+00 when c = 0). This falsification test demonstrates that strict block-orthogonality between the real watch-dilatation channel and imaginary U(1) phase channel is required to prevent cross-contamination between mass and electric charge.
