/-
  Project Barbarosa — Proposal (DRAFT)
  File: formal/proposals/2027-01-01/Q14_AnomalyLedgerGap.lean
  Title: Complete Standard Model Cubic, Mixed, Global Witten, Gravitational & B-L
         Anomaly Cancellation Ledger over Exact Integer Charges from the RCHO Split
  Target Question: Q14 (RCHO division-algebra structure, anomaly cancellation & ledger)
  Cross-links: Module 16 (Rayleigh p=1 vs p=2 grain fork),
               Module 20 (single-generation scaled-by-6 hypercharge core),
               Module 22 (3-generation C3 symmetry & C-parity neutrality)

  Axiom Firewall Status:
    - DRAFT — pure Lean 4 core (ZERO Mathlib imports).
    - Zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    - Pending live Lean 4 kernel check at https://live.lean-lang.org/
      (no local `lean` / `lake` / `elan` binary in sandbox VM).
    - Explicit Firewall Boundary (what is NOT proved here):
        * Does NOT derive the 32_ℂ = ℝ ⊗ ℂ ⊗ ℍ ⊗ 𝕆 representation content dynamically
          from Axioms 1–3.
        * Does NOT derive the bare fine-structure constant α ≈ 1/137, the relative
          sector mass scales M_f, or whether network vertex exchange selects p = 1 vs p = 2.
        * Does NOT prove continuous Lie-group gauge dynamics or RG running of sin²θ_W.
-/

namespace ProjectBarbarosa.Proposals.Q14

/-- Helper sum over `List Int` (pure Lean 4 core, no Mathlib). -/
def sumInt : List Int → Int
  | []      => 0
  | x :: xs => x + sumInt xs

/-- One color-grouped left-handed Weyl multiplet inside a single 32_ℂ (16-state)
    generation from the ℝ ⊗ ℂ ⊗ ℍ ⊗ 𝕆 (RCHO) Witt ladder split.
    All quantum numbers are exact integers (zero fractions, zero floating point):
      * `colorDim`   : 1 (singlet) or 3 (triplet / anti-triplet)
      * `nWitt`      : Witt occupation number in {0, 1, 2, 3}
      * `t3L2`       : 2 * T_3L in {-1, 0, +1}
      * `t3R2`       : 2 * T_3R_odd in {-1, 0, +1}
      * `su2Doublet` : 1 if component belongs to an SU(2)_L doublet, 0 if singlet
      * `su3Cubic`   : +1 for color 3, -1 for color 3̄, 0 for singlet
      * `su3Dynkin2` : 2 * T(R_c): 1 for color 3 / 3̄, 0 for singlet -/
structure RCHOMultiplet where
  colorDim   : Int
  nWitt      : Int
  t3L2       : Int
  t3R2       : Int
  su2Doublet : Int
  su3Cubic   : Int
  su3Dynkin2 : Int
deriving Repr, DecidableEq

/-- Exact scaled-by-6 weak hypercharge: 6 * Y = 2 * N_Witt - c + 3 * (2 * T_3R_odd).
    For the canonical RCHO split, `c = 3`. -/
def y6Shift (c : Int) (m : RCHOMultiplet) : Int :=
  2 * m.nWitt - c + 3 * m.t3R2

/-- Canonical RCHO weak hypercharge scaled by 6: 6 * Y = 2 * N_Witt - 3 + 3 * (2 * T_3R_odd). -/
def y6 (m : RCHOMultiplet) : Int := y6Shift 3 m

/-- Canonical electric charge scaled by 6: 6 * Q_EM = 3 * (2 * T_3L) + 6 * Y. -/
def q6 (m : RCHOMultiplet) : Int := 3 * m.t3L2 + y6 m

/-- Canonical baryon-minus-lepton charge scaled by 3: 3 * (B - L) = 2 * N_Witt - 3. -/
def bl3 (m : RCHOMultiplet) : Int := 2 * m.nWitt - 3

/-- Complete 16-Weyl-state Standard Model generation (including sterile ν_R^c)
    inside 32_ℂ = ℝ ⊗ ℂ ⊗ ℍ ⊗ 𝕆. -/
def oneGenRCHO : List RCHOMultiplet :=
  [ ⟨1, 0,  1,  0, 1,  0, 0⟩, -- ν_L
    ⟨1, 0, -1,  0, 1,  0, 0⟩, -- e_L
    ⟨3, 1,  0, -1, 0, -1, 1⟩, -- u_R^c
    ⟨3, 1,  0,  1, 0, -1, 1⟩, -- d_R^c
    ⟨3, 2,  1,  0, 1,  1, 1⟩, -- u_L
    ⟨3, 2, -1,  0, 1,  1, 1⟩, -- d_L
    ⟨1, 3,  0, -1, 0,  0, 0⟩, -- ν_R^c
    ⟨1, 3,  0,  1, 0,  0, 0⟩  -- e_R^c
  ]

/-- 15-Weyl-state minimal SM generation (omitting the RCHO Grade-3 sterile state ν_R^c). -/
def sm15NoNuR : List RCHOMultiplet :=
  [ ⟨1, 0,  1,  0, 1,  0, 0⟩, -- ν_L
    ⟨1, 0, -1,  0, 1,  0, 0⟩, -- e_L
    ⟨3, 1,  0, -1, 0, -1, 1⟩, -- u_R^c
    ⟨3, 1,  0,  1, 0, -1, 1⟩, -- d_R^c
    ⟨3, 2,  1,  0, 1,  1, 1⟩, -- u_L
    ⟨3, 2, -1,  0, 1,  1, 1⟩, -- d_L
    ⟨1, 3,  0,  1, 0,  0, 0⟩  -- e_R^c
  ]

/-- Falsification control: replace N_c = 3 with N_c = 2. -/
def wrongColorGen : List RCHOMultiplet :=
  [ ⟨1, 0,  1,  0, 1,  0, 0⟩,
    ⟨1, 0, -1,  0, 1,  0, 0⟩,
    ⟨2, 1,  0, -1, 0, -1, 1⟩,
    ⟨2, 1,  0,  1, 0, -1, 1⟩,
    ⟨2, 2,  1,  0, 1,  1, 1⟩,
    ⟨2, 2, -1,  0, 1,  1, 1⟩,
    ⟨1, 3,  0, -1, 0,  0, 0⟩,
    ⟨1, 3,  0,  1, 0,  0, 0⟩
  ]

/-! ## Part 1: Anomaly Coefficient Sums (Exact Integer Arithmetic) -/

/-- Total Weyl state multiplicity in a generation ledger. -/
def weylCount (g : List RCHOMultiplet) : Int :=
  sumInt (g.map (fun m => m.colorDim))

/-- [grav]^2 × U(1)_Y anomaly coefficient (scaled by 6): ∑ d_c * (6Y). -/
def grav2Y (g : List RCHOMultiplet) : Int :=
  sumInt (g.map (fun m => m.colorDim * y6 m))

/-- [U(1)_Y]^3 cubic hypercharge anomaly coefficient (scaled by 216): ∑ d_c * (6Y)^3. -/
def yCubic (g : List RCHOMultiplet) : Int :=
  sumInt (g.map (fun m => m.colorDim * y6 m * y6 m * y6 m))

/-- [SU(2)_L]^2 × U(1)_Y mixed anomaly (proportional to ∑ d_c * su2Doublet * 6Y). -/
def su2SqY (g : List RCHOMultiplet) : Int :=
  sumInt (g.map (fun m => m.colorDim * m.su2Doublet * y6 m))

/-- [SU(3)_c]^2 × U(1)_Y mixed anomaly (scaled by 12 = 2 * 6): ∑ 2T(R_c) * (6Y). -/
def su3SqY (g : List RCHOMultiplet) : Int :=
  sumInt (g.map (fun m => m.su3Dynkin2 * y6 m))

/-- [SU(3)_c]^3 cubic color anomaly: ∑ A(R_c). -/
def su3CubicSum (g : List RCHOMultiplet) : Int :=
  sumInt (g.map (fun m => m.su3Cubic))

/-- Twice the count of SU(2)_L Weyl doublets (so value / 2 = number of doublets). -/
def su2DoubletComponents (g : List RCHOMultiplet) : Int :=
  sumInt (g.map (fun m => m.colorDim * m.su2Doublet))

/-- [grav]^2 × U(1)_(B-L) anomaly coefficient (scaled by 3). -/
def grav2BL (g : List RCHOMultiplet) : Int :=
  sumInt (g.map (fun m => m.colorDim * bl3 m))

/-- [U(1)_(B-L)]^3 cubic anomaly coefficient (scaled by 27). -/
def blCubic (g : List RCHOMultiplet) : Int :=
  sumInt (g.map (fun m => m.colorDim * bl3 m * bl3 m * bl3 m))

/-- Total electric charge (scaled by 6): ∑ d_c * (6Q_EM). -/
def emChargeSum (g : List RCHOMultiplet) : Int :=
  sumInt (g.map (fun m => m.colorDim * q6 m))

/-- Cubic electric charge anomaly (scaled by 216): ∑ d_c * (6Q_EM)^3. -/
def emCubicSum (g : List RCHOMultiplet) : Int :=
  sumInt (g.map (fun m => m.colorDim * q6 m * q6 m * q6 m))

/-- Mixed [SU(3)_c]^2 × U(1)_EM anomaly (scaled by 12). -/
def su3SqEM (g : List RCHOMultiplet) : Int :=
  sumInt (g.map (fun m => m.su3Dynkin2 * q6 m))

/-! ## Part 2: Complete Single-Generation RCHO Anomaly Cancellation Theorems -/

/-- Theorem 14A: Complete 16-state RCHO generation cancels ALL Standard Model
    perturbative gauge & gravitational anomalies ([grav]^2 Y, Y^3, SU(2)^2 Y,
    SU(3)^2 Y, SU(3)^3). -/
theorem rcho_all_sm_anomalies_cancel :
    weylCount oneGenRCHO = 16 ∧
    grav2Y oneGenRCHO = 0 ∧
    yCubic oneGenRCHO = 0 ∧
    su2SqY oneGenRCHO = 0 ∧
    su3SqY oneGenRCHO = 0 ∧
    su3CubicSum oneGenRCHO = 0 := by
  decide

/-- Theorem 14B: Exact global SU(2)_L Witten anomaly cancellation:
    8 doublet components = 4 Weyl doublets per generation (even). -/
theorem rcho_witten_su2_even_doublets :
    su2DoubletComponents oneGenRCHO = 8 ∧
    (su2DoubletComponents oneGenRCHO / 2) % 2 = 0 := by
  decide

/-- Theorem 14C: Exact B-L gauge & gravitational anomaly cancellation for the
    16-state RCHO generation (requires Grade-3 sterile ν_R^c). -/
theorem rcho_bl_anomalies_cancel :
    grav2BL oneGenRCHO = 0 ∧
    blCubic oneGenRCHO = 0 := by
  decide

/-- Theorem 14D (Q14 Neutrality Ledger): Unbroken U(1)_EM has zero net charge
    (supporting Mach–Sciama neutral EM cancellation), zero cubic EM anomaly,
    and zero mixed [SU(3)_c]^2 × U(1)_EM anomaly. -/
theorem rcho_em_neutrality_and_vector_anomaly_free :
    emChargeSum oneGenRCHO = 0 ∧
    emCubicSum oneGenRCHO = 0 ∧
    su3SqEM oneGenRCHO = 0 := by
  decide

/-! ## Part 3: Multi-Generation (N_g = 3) & RCHO Hypercharge-Shift Uniqueness -/

/-- Theorem 14E: Scaling any vanishing per-generation anomaly by N_g = 3
    preserves exact cancellation, yields 48 Weyl states, and gives 12 SU(2)_L
    doublets (still even for the global Witten anomaly). -/
theorem three_gen_anomaly_ledger :
    3 * weylCount oneGenRCHO = 48 ∧
    3 * grav2Y oneGenRCHO = 0 ∧
    3 * yCubic oneGenRCHO = 0 ∧
    3 * su2SqY oneGenRCHO = 0 ∧
    3 * su3SqY oneGenRCHO = 0 ∧
    3 * su3CubicSum oneGenRCHO = 0 ∧
    3 * grav2BL oneGenRCHO = 0 ∧
    3 * blCubic oneGenRCHO = 0 ∧
    3 * emChargeSum oneGenRCHO = 0 ∧
    (3 * (su2DoubletComponents oneGenRCHO / 2)) % 2 = 0 := by
  decide

/-- Theorem 14F (Exact RCHO Offset Uniqueness for grav^2 × Y):
    For any integer shift `c` in `6*Y = 2*N_Witt - c + 3*(2*T_3R_odd)`,
    the gravitational-hypercharge sum equals `16 * (3 - c)`, which vanishes
    if and only if `c = 3` (the canonical RCHO Witt-ladder midpoint 3/2). -/
theorem rcho_hypercharge_shift_uniqueness (c : Int) :
    sumInt (oneGenRCHO.map (fun m => m.colorDim * y6Shift c m)) = 16 * (3 - c) ∧
    (sumInt (oneGenRCHO.map (fun m => m.colorDim * y6Shift c m)) = 0 ↔ c = 3) := by
  have hlin :
      sumInt (oneGenRCHO.map (fun m => m.colorDim * y6Shift c m)) = 16 * (3 - c) := by
    dsimp [oneGenRCHO, sumInt, y6Shift]
    omega
  refine ⟨hlin, ?_⟩
  rw [hlin]
  omega

/-! ## Part 4: Honest Negative / Falsification Controls -/

/-- Theorem 14G (Negative Control — Omitting ν_R^c):
    The 15-state minimal SM still cancels all perturbative SM hypercharge anomalies,
    yet FAILS both `grav^2 × (B-L)` (-3 ≠ 0) and `[U(1)_(B-L)]^3` (-27 ≠ 0). -/
theorem sm15_without_nur_fails_bl_anomalies :
    weylCount sm15NoNuR = 15 ∧
    grav2Y sm15NoNuR = 0 ∧
    yCubic sm15NoNuR = 0 ∧
    grav2BL sm15NoNuR = -3 ∧
    blCubic sm15NoNuR = -27 ∧
    grav2BL sm15NoNuR ≠ 0 ∧
    blCubic sm15NoNuR ≠ 0 := by
  decide

/-- Theorem 14H (Negative Control — Wrong Color Dimension N_c = 2):
    Replacing N_c = 3 with N_c = 2 still keeps `grav^2 × Y = 0` and net
    `EM = 0`, yet FAILS cubic hypercharge (`54 / 216 = 1/4 ≠ 0`),
    mixed `[SU(2)_L]^2 × U(1)_Y` (`-2 / 12 = -1/6 ≠ 0`), and global
    Witten `SU(2)_L` doublet parity (3 doublets, odd). -/
theorem wrong_color_nc2_breaks_anomalies :
    grav2Y wrongColorGen = 0 ∧
    emChargeSum wrongColorGen = 0 ∧
    yCubic wrongColorGen = 54 ∧
    su2SqY wrongColorGen = -2 ∧
    yCubic wrongColorGen ≠ 0 ∧
    su2SqY wrongColorGen ≠ 0 ∧
    (su2DoubletComponents wrongColorGen / 2) % 2 = 1 := by
  decide

/-! ## Axiom Firewall Audit Commands (run at https://live.lean-lang.org/) -/
#print axioms rcho_all_sm_anomalies_cancel
#print axioms rcho_witten_su2_even_doublets
#print axioms rcho_bl_anomalies_cancel
#print axioms rcho_em_neutrality_and_vector_anomaly_free
#print axioms three_gen_anomaly_ledger
#print axioms rcho_hypercharge_shift_uniqueness
#print axioms sm15_without_nur_fails_bl_anomalies
#print axioms wrong_color_nc2_breaks_anomalies

end ProjectBarbarosa.Proposals.Q14
