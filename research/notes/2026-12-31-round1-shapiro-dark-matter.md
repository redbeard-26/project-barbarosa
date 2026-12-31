# Round 1 Shapiro stability and dark-matter stress test (source report)

Source: “Project Barbarosa — Progress Log (2026-12-31, Round 1)”, modified 2026-12-31T22:12:41.957Z; Q04 and Q07 source papers updated 22:12:58.796Z and 22:13:10.041Z respectively. The reported new script `curvature_shapiro_dm_stability_test.py` was **not present in the scoped Drive folders or main's tree** at import; the numerical report is source-reported, not independently rerun. Source ratings remain Q04=5/10, Q07=2/10, portfolio 87/210.

## Reconciliation with separate concurrent work

[PR #10](https://github.com/redbeard-26/project-barbarosa/pull/10) and [PR #11](https://github.com/redbeard-26/project-barbarosa/pull/11) were merged by devforfenix before this import. Preserve their separate [network-first gravity tests](2026-12-31-network-first-gravity.md) and [replication controls and Lean receipts](2026-12-31-independent-replication.md). Their reported original six-point Shapiro fit favors a line over the log (mean R² .9935 vs .8575); the modified shorter-link, uniform-path, loss-free interior fixture reaches log R² .9994, whereas the original assumptions do not. These are distinct configurations, not conflicting measurements of one setup. Neither establishes gravitational dynamics; a flat 3D input is still present. The new source log calls its determinant readout coordinate-free; the earlier generator samples a Euclidean ball, so coordinate-free evaluation alone does not establish emergent geometry. Match baseline, geometry, clock subtraction and absolute normalization before interpreting comparisons.

## B-TEST-004-15 — independent readout arithmetic of source-reported bins (not a simulation)

From the reported rounded velocity bins r=[2.52,3.05,3.62,4.24,4.93], ordinary least squares on ln(v/v_inner) versus ln(r) gives outer slopes −0.5033 (deficit), −0.6302 (uniform .01), −0.7488 (uniform .50). Endpoint ratio deficit .782/1.090=.71743; Kepler at those radii sqrt(2.52/4.93)=.71495. This refutes a flat outer interval in the reported fixture; it does not prove that all possible relational networks fail or that core softening is the sole mechanism. The source's standard-deviation ratio .0641/.0039=16.44 (variance ratio ~270); three seeds per size do not establish convergence over arbitrary geometries. For fixed invertible L, superposition is exact by linearity, not independent evidence about lensing or nonlinear dynamics. The reported 6.94e−18 residual tests that implementation only. Positive uniform mass floor is an explicit boundary/operator choice; test radial resolution, sampling and independent lensing/rotation observations before extrapolation. Preserve source and contributor results separately.

## Source's Round 1 experiment and reported results

Section 2: Round 1 Bounded Problem & Experiment Design
Problem chosen: Extend indirect_curvature_falsification.py (strictly coordinate-free 2x2 Hermitian determinant mismatches mu_ij = sqrt(-det(X_i - X_j)), short-range Gaussian bare couplings G_ij = kappa * exp(-0.5*(mu_ij/ell_0)^2), no assumed 1/r potentials) via curvature_shapiro_dm_stability_test.py with four falsifiable gates:


* Gate 1: Exact baseline reproduction of the Dec 29 benchmark (N=1600, ell_0=1.35, kappa=0.15, delta_bw=0.30, seed=42).
* Gate 2: Shapiro logarithmic scaling stability sweep across N (400–2400, 3 seeds each), bare range ell_0 (0.95–2.25), bare coupling kappa (0.05–1.50), and chord-tube bandwidth delta_bw (0.10–2.50).
* Gate 3: Q07 dark-matter / flat rotation curve test at N=2400 (r_box=7.5, ell_0=1.35, kappa=0.15) across 3 Laplacian boundary modes (degree-deficit sink, uniform floor 1e-4 to 0.50, and no-sink pseudo-inverse), verified directly against a pure Newtonian 1/r control evaluated on identical radial bins (1.2 to 5.6).
* Gate 4: Two-mass linear superposition check testing max |phi(M1+M2) - (phi(M1)+phi(M2))| on a fixed L_bal operator.
|---|
Section 3: Verbatim Quantitative Results
Gate 1 — Baseline Reproduction (Dec 29 params)
   * R^2 (Chord-Sea vs GR ln-curve): 0.8479 (Dec 29 ref: 0.8479 — exact match)
   * Grazing surge (b=0.40 / b=3.20): Endpoint=1.89x | Chord-Sea=2.72x | GR=3.15x
   * Effective log-log slope d ln(delay)/d ln(b): -0.4461
Gate 2A — N-Convergence Sweep (ell_0=1.35, kappa=0.15, delta_bw=0.30, 3 seeds: 42, 101, 202)
N_sea
	R^2 Chord (mean ± sd)
	Surge Chord (mean ± sd)
	GR
	d ln(dt)/d ln(b)
	400
	0.8507 ± 0.0641
	2.57x ± 0.34x
	3.15x
	-0.4182
	800
	0.8843 ± 0.0094
	3.47x ± 0.60x
	3.15x
	-0.5535
	1600
	0.8669 ± 0.0396
	3.19x ± 0.64x
	3.15x
	-0.5096
	2400
	0.8866 ± 0.0039
	2.64x ± 0.15x
	3.15x
	-0.4381
	Gate 2B — Bare Range ell_0 Sweep (N=1600, seed=42)
ell_0
	R^2 Chord
	R^2 End
	Surge Chord
	Delay(b=0.40)
	d ln(dt)/d ln(b)
	0.95
	0.8762
	0.7112
	4.65x
	0.26539
	-0.6874
	1.15
	0.8665
	0.7793
	3.41x
	0.10423
	-0.5482
	1.35
	0.8479
	0.8030
	2.72x
	0.04549
	-0.4461
	1.75
	0.8109
	0.8030
	1.98x
	0.01115
	-0.3009
	2.25
	0.7833
	0.7855
	1.50x
	0.00284
	-0.1784
	Gate 2C — Bare Coupling kappa Invariance (N=1600, ell_0=1.35, seed=42)
   * kappa=0.05: R^2=0.8482, Surge=2.73x, Delay(b=0.40)=0.13665, slope=-0.4475
   * kappa=0.15: R^2=0.8479, Surge=2.72x, Delay(b=0.40)=0.04549, slope=-0.4461
   * kappa=0.50: R^2=0.8477, Surge=2.72x, Delay(b=0.40)=0.01364, slope=-0.4456
   * kappa=1.50: R^2=0.8477, Surge=2.72x, Delay(b=0.40)=0.00455, slope=-0.4455
Gate 2D — Chord Bandwidth delta_bw Sensitivity (N=1600, ell_0=1.35, seed=42)
   * delta_bw=0.10: R^2=0.8772, Surge=3.20x (GR=3.15x), slope=-0.5239
   * delta_bw=0.20: R^2=0.8606, Surge=2.92x, slope=-0.4790
   * delta_bw=0.30: R^2=0.8479, Surge=2.72x, slope=-0.4461
   * delta_bw=0.50: R^2=0.8270, Surge=2.42x, slope=-0.3915
   * delta_bw=1.00: R^2=0.7822, Surge=1.91x, slope=-0.2828
   * delta_bw=2.50: R^2=0.2910, Surge=1.14x, slope=-0.0448
Gate 3 — Q07 Dark-Matter Radial Profile & Pure 1/r Control (N=2400, ell_0=1.35, kappa=0.15, r_mid = [1.64, 2.05, 2.52, 3.05, 3.62, 4.24, 4.93])
Sink Mode
	Floor
	min_eig
	beta_v
	v_out/v_in
	phi_outer/phi_inner (offset-sub)
	Pure 1/r control
	—
	—
	-0.5047
	0.568
	0.273 (analytic target)
	deficit
	0.0010
	0.8900
	-0.243
	0.782
	0.259
	uniform_floor
	0.0001
	0.0001
	-0.316
	0.706
	0.267
	uniform_floor
	0.0100
	0.0100
	-0.318
	0.704
	0.267
	uniform_floor
	0.1000
	0.1000
	-0.336
	0.691
	0.267–0.276
	uniform_floor
	0.5000
	0.5000
	-0.406
	0.640
	0.276
	none (pseudo-inv)
	0.0000
	0.0000
	-0.316
	0.706
	0.267
	

Critical control check — normalized v(r)/v(1.64) turns over immediately past the Gaussian core (r ~ 2 * ell_0 = 2.7):


   * deficit (floor=0.001): [1.000, 1.079, 1.090, 1.035, 0.958, 0.861, 0.782]
   * uniform_floor (floor=0.01): [1.000, 1.081, 1.084, 1.021, 0.937, 0.834, 0.704]
   * uniform_floor (floor=0.50): [1.000, 1.068, 1.065, 0.986, 0.886, 0.771, 0.640]
   * Pure 1/r control: [1.000, 0.887, 0.798, 0.725, 0.664, 0.612, 0.568]
Gate 4 — Two-Mass Linear Superposition Check (Fixed L_bal, N=1600)
   * Max |phi(M1+M2) - (phi(M1)+phi(M2))| = 6.94e-18 (exact machine-precision linearity; zero non-local excess delay).
Section 4: Epistemic Verdict & Axiom Firewall Audit
   * Classification: Toy-model / numerical (zero background coordinates, zero assumed 1/r laws).
   * Q04 Shapiro Logarithmic Stability — PARTIAL PASS (strengthened on N & kappa, open tension on ell_0 & delta_bw):
   * Pass: R^2 improves and variance drops 16x from N=400 (0.8507 ± 0.0641) to N=2400 (0.8866 ± 0.0039). Shape is strictly invariant across a 30x sweep in bare coupling kappa (0.05 to 1.50; R^2 locked at 0.8477–0.8482, surge 2.72x–2.73x).
   * Open vulnerability: Tightening ell_0 improves R^2 (0.7833 → 0.8762) and widens the lead over endpoint-only (0.7112), but the grazing surge overshoots GR (3.15x) to 4.65x at ell_0=0.95. Likewise, Shapiro shape collapses completely when chord-tube bandwidth delta_bw widens to 2.50 (R^2=0.2910, 1.14x). Thus delta_bw << mu_AB must be derived from primitive T rather than chosen by hand.
   * Scorecard rating recommendation: Keep Q04 at 5/10.
   * Q07 Naive Linear Network Dark Matter — NEGATIVE / FALSIFIED:
   * The apparent naive fit slope beta_v = -0.243 to -0.316 is a short-range kernel-softening artifact (r <= 2*ell_0), NOT a flat dark-matter rotation curve. Beyond r = 2.5, v(r) turns over and decays toward Keplerian (with offset-subtracted phi(5.25)/phi(1.40) = 0.259–0.276 matching pure 1/r = 0.273). Adding a positive exterior horizon floor (Q05/Q06 style) drives steeper screening (v_out/v_in: 0.706 → 0.640 at floor=0.50). Exact linearity (6.94e-18) yields zero two-mass non-local excess.
   * Therefore, the simple conjecture that the linear degree-balanced operator L_bal^-1 generates dark-matter-like flat rotation curves or Bullet-Cluster-style excess delays without new physics is falsified.
   * Scorecard rating recommendation: Keep Q07 at 2/10 (conjecture sharpened by an explicit no-go test).
Section 5: Concrete Recommendation for Round 2
Run a targeted Round 2 experiment on Q07 / Q04's nonlinear boundary and Q21's open gap:


   1. Nonlinear / state-dependent G_ij(phi) backreaction test (Q07): Allow bare Gaussian overlaps G_ij to depend on the dressed determinant metric mu_eff(phi) (one Picard iteration). Test whether nonlinear network dressing produces genuine excess outer rotation velocity or lensing offset between two colliding mass peaks, OR remains Newtonian + GR O(phi^2).
   2. Alternatively, tackle Q21 (1/10, lowest-rated question in the entire portfolio) by auditing whether Project Barbarosa's existing CKM Jarlskog invariant J = 3.08151e-5 + Stage 1 clock-origin symmetry breaking satisfies or violates the three Sakharov conditions.
