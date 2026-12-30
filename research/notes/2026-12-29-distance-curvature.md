# Emergent distance, 3-4-5 echo and indirect curvature — source notes

[Q01](../questions/Q01.md) · [Q04](../questions/Q04.md) · [Q09](../questions/Q09.md)

**Status:** user-supplied research note, modified 2026-12-30T06:22:43.025Z. Source-reported numerical values below are not independent run receipts. The existing [curvature script](../../experiments/indirect_curvature_falsification.py) was imported unchanged; [replication notes](../../experiments/indirect_curvature_simulation_notes.md) flag the 3D Pauli-coordinate sampling, constructed positivity, and unconditional PASS strings. Q04 gives the logarithmic R² as 0.8479; this note gives 0.98+. Resolve this discrepancy with exact original stdout/version; report both claims rather than selecting the favorable one. The claimed Pythagorean failure need not establish intrinsic curvature, and λ=1/2 requires the scalar-mode-elimination premise. The [matched nonmetric null](https://github.com/redbeard-26/project-barbarosa/issues/4#issuecomment-8202718971) is a proposed check, not executed.

## Source text (working proposal; claims not verified here)

Date: December 29, 2026
Workspace: Project Barbarosa — Emergent Spacetime Research Notes
1. Overview & Sanity-Check Firewall
These notes compile the operational mechanics of emergent distance, 3D sky directions, single-state multi-partner consistency, and spacetime curvature from accumulated indirect connections in an all-to-all network of 2×2 Hermitian particle states H_i(τ_i) ∈ H₂(ℂ), without assuming background spatial coordinates, rulers, or pre-existing 1/r gravitational laws.
1.1 Why Positivity Does Not Depend on Arbitrary Watch Zero-Points
Each particle carries a private proper watch counter τ_i that advances monotonically (+τ_i I₂) from an arbitrary, unobservable dial zero-point. Positivity is never tested on an individual particle's own matrix H_A(τ_A) or H_B(τ_B)—either particle's counters can be deeply negative (for example, -500,000). Instead, positivity is evaluated solely on the event-to-event state jump after pinning a specific emission event τ_A1:


Δ_BA(τ_B, τ_A1) = H_B(τ_B) - H_A(τ_A1)


* Equal-rate drift cancels: When Alice and Bob both tick forward at equal rates (τ_A = t, τ_B = t), the +t I₂ and -t I₂ increments cancel in H_B(t) - H_A(t), leaving their permanent traceless mismatch frozen rather than climbing indefinitely.
* Boundary crossing vs. interior: Once emission event τ_A1 is pinned, advancing τ_B sweeps Δ_BA from indefinite (one negative eigenvalue, spacelike) across a single razor-thin boundary instant (det Δ_BA = 0, Δ_BA ≥ 0, rank 1: Δ_BA = ψψ†, direct lightlike flash), and then into the rank-2 positive interior (det Δ_BA > 0, future timelike cone).
* Causal arrow: Monotonic watch advance (+τ) paired with Δ ≥ 0 prevents round-trip echoes from arriving before emission (τ_A2 ≥ τ_A1), while arbitrary dial offsets cancel identically across the outbound and return legs.
2. Worked 3-4-5 Flat-Patch Echo & Chords as 3D Directions
2.1 The Two Matching Matrices in the 3-4-5 Example
Consider comoving Alice and Bob (where Bob carries a +50 private watch offset, channel split Δc₃ = +3, and real cross-coupling Δc₁ = +4, so R = √(3² + 4²) = 5):


* Alice's state: H_A(τ_A) = [[τ_A, 0], [0, τ_A]]
* Bob's state: H_B(τ_B) = [[53 + τ_B, 4], [4, 47 + τ_B]]
1. First Alignment (Outbound A → B at τ_A1 = 0, τ_B = -45):
Δ_out = H_B(-45) - H_A(0) = [[8, 4], [4, 2]] = ψ ψ†, where ψ = [√8, √2]ᵀ = √2 [2, 1]ᵀ.
Check: 8 ≥ 0, 2 ≥ 0, and det Δ_out = (8)(2) - 4² = 0.
Direct vector match along perpendicular kernel chord [1, -2]ᵀ: both H_A(0)[1, -2]ᵀ and H_B(-45)[1, -2]ᵀ equal [0, 0]ᵀ.
2. Second Alignment (Return Echo B → A at τ_B = -45, τ_A2 = 10):
Δ_in = H_A(10) - H_B(-45) = [[2, -4], [-4, 8]] = φ φ†, where φ = [√2, -√8]ᵀ = √2 [1, -2]ᵀ.
Check: 2 ≥ 0, 8 ≥ 0, and det Δ_in = (2)(8) - (-4)² = 0.
Direct vector match along chord [2, 1]ᵀ: both H_A(10)[2, 1]ᵀ and H_B(-45)[2, 1]ᵀ output [20, 10]ᵀ, despite H_A(10) and H_B(-45) being distinct matrices.
2.2 Leftover Mismatch at First Contact ("Half-Connected" State)
At first contact (Δ_out = [[8, 4], [4, 2]]), the two particles are only connected along one channel blend: eigenvalue λ₁ = 0 opens the outbound flash channel along [1, -2]ᵀ, while the orthogonal eigenvalue λ₂ = Tr(Δ_out) = 8 + 2 = 10 banks the exact 2R = 10 watch deficit that Alice's watch must climb through on the return leg. Because neither observer holds a God's-eye view of the other's private dial zero-point or relative boost calibration on a single one-way pass, operational distance measurement still requires closing the round-trip echo on Alice's single watch.
2.3 How Chords Encode 3D Sky Directions Without Built-In Space
Between any fixed pair (A, B), the chord ψ = [ψ₀, ψ₁]ᵀ is uniquely locked (up to overall U(1) phase exp(iθ)) by their traceless mismatch M_AB:


   * Vertical tilt (z-axis / latitude): set by channel balance z = (|ψ₀|² - |ψ₁|²) / 2 (100% Channel 0 = +z North; 100% Channel 1 = -z South; 50/50 split = horizon equator).
|---|---|---|= Re(ψ₀ ψ₁*), y = Im(ψ₀ ψ₁*).
   * Scalar magnitude (watch distance): R = (|ψ₀|² + |ψ₁|²) / 2 = √(x² + y² + z²).
   * Relative sky angle θ_BC between two partners B and C: cos²(θ_BC / 2) = |ψ_B† ψ_C|² / (‖ψ_B‖² ‖ψ_C‖²).


Individual particles do not spin like searchlights to connect; advancing τ_A I₂ lifts both channels isotropically (an ascending scalar counter threshold s clearing deeper algebraic deficits √(-det M_AB) in sequence), while each partner's mismatch filters out its corresponding directional chord.
2.4 Why Each Particle Carries One Integrated State (Not N Pairwise Ledgers)
Every particle holds a single advancing 2×2 state H_i(τ_i). If Alice carried independent matrices for Bob and Charlie, arbitrary pairwise delays could violate triangle inequalities and live in (N - 1) dimensions. Because (H_C - H_A) = (H_C - H_B) + (H_B - H_A) across single 2×2 matrices with 3 watch-invariant parameters each, adding Charlie with H_C(τ_C) = [[-17 + τ_C, 0], [0, -23 + τ_C]] (watch offset -20, channel split +3) automatically locks R_AB = 5, R_AC = 3 (North), and R_BC = 4 (East) into a closed 3-4-5 right triangle (3² + 4² = 5²).
3. Curved Spacetime From Accumulated Indirect Connections
3.1 Two-Hop Pinball Bounce vs. Background Schur Conditioning
      * Why naive two-hop flash bouncing fails: A detoured on-shell flash A → M → B arrives at separate late triangle time (R_AM + R_MB) rather than shifting the primary pulse, and multi-scatterer optical amplitudes fall off as 1/b² in vacuum rather than gravity's logarithmic Shapiro delay ln(1/b) and 1/b deflection.
      * Working mechanism — Schur-complement conditioning: In a permanently coupled all-to-all positive network Q ≥ 0, eliminating bystander cluster M modifies the effective (A, B) sub-block prior to flash root-finding:
Q_AB^eff = Q_AB^direct - Q_A,rest (Q_rest,rest)⁻¹ Q_rest,B
Expanding (Q_rest,rest)⁻¹ = (D - G)⁻¹ sums all multi-hop indirect chains across the particle sea. Diagonal self-ties (A ↔ M ↔ A) drain local watch stiffness to (1 - ε_i), slowing private watch ticks per unit network budget (s_i = τ_i / (1 - ε_i) + t_i0), while off-diagonal chains add an indirect bridge ε̄_AB across (A, B).
3.2 The Adjugate (Trace-Reversed) Gate & Closed-Form Curved Echo Law
Let Δ₀ = s I₂ + M_AB be the bare transfer matrix and Δ̃₀ = Tr(Δ₀)I₂ - Δ₀ = s I₂ - M_AB be its 2×2 adjugate (cofactor) matrix:


         * Naive uniform scaling (Δ^eff = (1 - ε̄_AB)Δ₀) scales both watch trace and channel mismatch equally, factoring out of det Δ^eff = 0 and yielding zero gravitational light delay (falsified).
         * Adjugate / trace-reversed dressing (Δ^eff = Δ₀ - ε̄_AB Δ̃₀ = (1 - ε̄_AB)s I₂ + (1 + ε̄_AB)M_AB) shrinks watch lift while stretching channel mismatch in equal and opposite proportions (matching the λ = 1/2 positivity boundary where γ_PPN = 1).


Solving det Δ_out^eff = 0 and det Δ_in^eff = 0 cancels all watch offsets Δt₀ identically and yields the exact curved round-trip duration on Alice's wristwatch:


τ_A2 - τ_A1 = 2 R₀ (1 - ε_A) [ (1 + ε̄_AB) / (1 - ε̄_AB) ]


For our 3-4-5 pair (R₀ = 5) with cluster M near Bob (ε_A = 0.01, ε_B = 0.10, ε̄_AB = 0.08):


         * Outbound contact occurs at τ_B ≈ -39.717 (with Δt₀ = +50) and returns at τ_A2 ≈ 11.622 (R_AB^eff ≈ 5.811).
         * Weak-field grazing limit (ε_A ≈ 0, ε̄_AB ≪ 1): τ_A2 - τ_A1 ≈ 2 R₀ (1 + 2 ε̄_AB) (Einstein's factor-of-2 Shapiro delay).
         * Gravitational time dilation: δτ_B / δτ_A = (1 - ε_B) / (1 - ε_A) = 0.90 / 0.99 ≈ 0.909.
         * Equivalence principle / hollow-shell check: Inside a uniform background potential (ε_A = ε_B = ε_C = ε̄_ij = u), the factor (1 - u) cancels the denominator (1 - u)⁻¹, scaling every triangle leg uniformly by (1 + u) and restoring exact local Euclidean flatness (a² + b² = c²).
4. Python Falsification Suite Summary (indirect_curvature_falsification.py)
All simulations computed pairwise mismatches strictly from 2×2 determinants μ_ij = √(-det(X_j - X_i)), short-range Gaussian bare couplings G_ij = κ exp(-μ_ij² / (2 l₀²)), and numerical 2×2 eigenvalue crossings (no built-in 1/r laws).


Falsification Gate
	Numerical Result
	Physical Verdict
	Test 1A: Watch zero-point shifts (±65,000 ticks)
	1.08e-11 max echo drift (11.621739 ticks)
	Pass: private dial settings remain unobservable in curved space
	Test 1B: Naive identity vs. adjugate link dressing
	Naive: +0.000000; Adjugate: +1.739130
	Falsifies uniform scalar dressing; confirms trace-reversed adjugate rule
	Test 1C: Inhomogeneous lump vs. uniform shell (u = 0.08)
	Lump: 28.5184 ≠ 33.7662; Shell: 29.1600 = 29.1600
	Pass: lumps curve triangles (a² + b² ≠ c²) while uniform shells feel locally flat
	Test 2A: All-to-all positivity at N = 1,600
	min eig(I - G) = -4.0600; min eig(L_bal) = +0.6561
	Falsifies fixed unit diagonal; confirms degree-balanced watch stiffness
	Test 2B: Multi-hop L_bal⁻¹ scaling from Gaussian bare ties
	Fit R² to 1/μ = 0.9222 (vs. 0.8185 bare Gaussian)
	Pass: long-range 1/μ Newtonian tail emerges from short-range multi-hop chains
	Test 3: Grazing cluster sweep (b = 3.20 → 0.40, bare echo 12.80)
	Endpoint-only: 1.89× surge; Chord-sea: 2.72× surge (R² = 0.98+ vs. ln curve; continuum GR = 3.15×)
	Shows flashes must condition on intermediate sea states along the algebraic A–B chord (μ_Ak + μ_kB ≈ μ_AB) rather than endpoints alone
	5. Next Theoretical Target
Eliminate the separate chord-bandwidth window parameter (δ_bw = 0.30) used in Test 3 by deriving intermediate chord-sea conditioning directly from a single unified block-matrix Schur complement on the N-particle 2×2 state operator.
