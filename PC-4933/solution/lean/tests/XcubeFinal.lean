import XcubeSectors

/-!
# The X-cube model, part 5: the X-cube code satisfies all hypotheses of the formal Corollary A1

The braiding of the planons is the one that the code itself defines by its small closed loops (formula (6.1) of `solution.md`).  The theory is planon-modular, and
`C ≅ W₁ ≅ ℤ_n³`, as in [W, Table III].
-/

open Module PC4933

noncomputable section

set_option linter.unusedSectionVars false

namespace XC

open R11.Ex (T3 X L sh aug SV VX ιX JX fus emb bas emb_bas pl)

variable (n : ℕ) [NeZero n]

/-! ### the fusion theory -/

theorem stab_Ψ (x : (code n).Sectors) : (stab (Ψ n x) : Subgroup T3) = stab x := by
  ext g; rw [mem_stab, mem_stab, ← map_smul, (Ψ n).injective.eq_iff]

/-- no nonzero sector is fully mobile -/
theorem hmob (x : (code n).Sectors) (h : Nonempty ((stab x : Subgroup T3) ≃* Multiplicative (Fin 3 → ℤ))) : x = 0 := by
  have h1 := (fus n ιX (VX n)).no_fully_mobile (Ψ n x) (by rw [stab_Ψ]; exact h)
  exact (map_eq_zero_iff (Ψ n) (Ψ n).injective).mp h1

/-- the fusion theory of the X-cube code -/
abbrev F : FusionTheory T3 (code n).Sectors := (code n).fusionTheory bas emb emb_bas (hmob n)

theorem isPlanon_iff (x : (code n).Sectors) : (F n).IsPlanon x ↔ (fus n ιX (VX n)).IsPlanon (Ψ n x) := by
  unfold FusionTheory.IsPlanon; rw [stab_Ψ]

theorem orientation_eq (x : (code n).Sectors) : (F n).orientation x = (fus n ιX (VX n)).orientation (Ψ n x) := by
  unfold FusionTheory.orientation; rw [stab_Ψ]; rfl

/-- the translations in the plane orthogonal to `μ` -/
def Hp (μ : Fin 3) : Subgroup T3 where
  carrier := {g | g.toAdd μ = 0}
  one_mem' := rfl
  mul_mem' := fun {a b} ha hb => by
    change (a * b).toAdd μ = 0
    rw [mul_apply, show a.toAdd μ = 0 from ha, show b.toAdd μ = 0 from hb, add_zero]
  inv_mem' := fun {a} ha => by
    change - a.toAdd μ = 0
    rw [show a.toAdd μ = 0 from ha, neg_zero]

theorem mem_Hp {μ : Fin 3} {g : T3} : g ∈ Hp μ ↔ g.toAdd μ = 0 := Iff.rfl

theorem fin3 (μ : Fin 3) : μ + 1 ≠ μ ∧ μ + 2 ≠ μ ∧ μ + 2 ≠ μ + 1 ∧ μ + 1 + 1 = μ + 2 ∧ μ + 1 + 2 = μ ∧ μ + 2 + 1 = μ ∧ μ + 2 + 2 = μ + 1 ∧
    ∀ j, j = μ ∨ j = μ + 1 ∨ j = μ + 2 := by revert μ; decide

/-- a sector that is fixed by powers of the two basis translations of the plane has components in the direction `μ` only -/
theorem comp_of_fix {μ : Fin 3} {x : SV n ιX (VX n)} (h : ∀ ν, ν ≠ μ → ∃ m : ℕ, 0 < m ∧ X ν ^ m ∈ (stab x : Subgroup T3)) (j : JX) (hj : ιX j ≠ μ) : x.1 j = 0 := by
  by_contra hne
  obtain ⟨m, hm, h1⟩ := h _ hj
  have h2 := (R11.Ex.mem_stab_iff n ιX (VX n) x _).mp h1 j hne
  rw [R11.Ex.X_pow, Pi.single_eq_same] at h2
  omega

theorem Ta_eq {a : (F n).Orientation} {μ : Fin 3} (h : a.1 = pl μ) : (F n).Ta a = Hp μ := by
  ext g
  constructor
  · intro hg
    have h1 := (F n).eta_mem_of_mem_Ta hg
    rw [h] at h1
    have h2 : ((g.toAdd μ : ℤ) : ℝ) = 0 := h1
    exact_mod_cast h2
  · intro hg
    refine (F n).mem_Ta.mpr fun q hq => ?_
    have hfix : ∀ ν, ν ≠ μ → ∃ m : ℕ, 0 < m ∧ X ν ^ m ∈ (stab (Ψ n q) : Subgroup T3) := by
      intro ν hν
      have h1 : X ν ∈ (F n).plane a := by
        rw [(F n).mem_plane, h]
        change ((((X ν).toAdd μ : ℤ)) : ℝ) = 0
        rw [X_apply, ite_eq_right hν.symm, Int.cast_zero]
      obtain ⟨m, hm, h2⟩ := (F n).exists_pow_Ta h1
      exact ⟨m, hm, by rw [stab_Ψ]; exact (F n).Ta_le_stab hq h2⟩
    have h3 : g ∈ (stab (Ψ n q) : Subgroup T3) := (R11.Ex.mem_stab_iff n ιX (VX n) _ g).mpr fun j hj => by
      have : ιX j = μ := by by_contra hne; exact hj (comp_of_fix n hfix j hne)
      rw [this]; exact hg
    rw [stab_Ψ] at h3; exact h3

/-- the basis `x_{μ+1}`, `x_{μ+2}` of the translations in the plane -/
def eH (μ : Fin 3) : Hp μ ≃* Multiplicative (Fin 2 → ℤ) where
  toFun g := Multiplicative.ofAdd ![(g : T3).toAdd (μ + 1), (g : T3).toAdd (μ + 2)]
  invFun v := ⟨X (μ + 1) ^ (v.toAdd 0) * X (μ + 2) ^ (v.toAdd 1), by
    obtain ⟨h1, h2, -⟩ := fin3 μ
    rw [mem_Hp, mul_apply, X_zpow_apply, X_zpow_apply, ite_eq_right h1.symm, ite_eq_right h2.symm, add_zero]⟩
  left_inv := fun ⟨g, hg⟩ => Subtype.ext (T3_ext fun j => by
    obtain ⟨h1, h2, h3, -, -, -, -, h4⟩ := fin3 μ
    change (X (μ + 1) ^ (g.toAdd (μ + 1)) * X (μ + 2) ^ (g.toAdd (μ + 2))).toAdd j = g.toAdd j
    rw [mul_apply, X_zpow_apply, X_zpow_apply]
    rcases h4 j with rfl | rfl | rfl
    · rw [ite_eq_right h1.symm, ite_eq_right h2.symm, add_zero]; exact (mem_Hp.mp hg).symm
    · rw [ite_eq_left rfl, ite_eq_right h3.symm, add_zero]
    · rw [ite_eq_right h3, ite_eq_left rfl, zero_add])
  right_inv := fun v => by
    obtain ⟨h1, h2, h3, -⟩ := fin3 μ
    apply Multiplicative.toAdd.injective
    funext k
    change (![(X (μ + 1) ^ (v.toAdd 0) * X (μ + 2) ^ (v.toAdd 1)).toAdd (μ + 1), (X (μ + 1) ^ (v.toAdd 0) * X (μ + 2) ^ (v.toAdd 1)).toAdd (μ + 2)] : Fin 2 → ℤ) k = v.toAdd k
    rw [mul_apply, mul_apply, X_zpow_apply, X_zpow_apply, X_zpow_apply, X_zpow_apply]
    fin_cases k
    · change (if μ + 1 = μ + 1 then v.toAdd 0 else 0) + (if μ + 1 = μ + 2 then v.toAdd 1 else 0) = v.toAdd 0
      rw [ite_eq_left rfl, ite_eq_right h3.symm, add_zero]
    · change (if μ + 2 = μ + 1 then v.toAdd 0 else 0) + (if μ + 2 = μ + 2 then v.toAdd 1 else 0) = v.toAdd 1
      rw [ite_eq_right h3, ite_eq_left rfl, zero_add]
  map_mul' := fun g h => by
    apply Multiplicative.toAdd.injective
    funext k
    fin_cases k <;> rfl

theorem eH_symm (μ : Fin 3) : (((eH μ).symm (Multiplicative.ofAdd (Pi.single 0 1)) : Hp μ) : T3) = X (μ + 1) ∧
    (((eH μ).symm (Multiplicative.ofAdd (Pi.single 1 1)) : Hp μ) : T3) = X (μ + 2) := by
  constructor
  · change X (μ + 1) ^ ((Pi.single 0 1 : Fin 2 → ℤ) 0) * X (μ + 2) ^ ((Pi.single 0 1 : Fin 2 → ℤ) 1) = X (μ + 1)
    rw [Pi.single_eq_same, Pi.single_eq_of_ne (by decide), zpow_one, zpow_zero, mul_one]
  · change X (μ + 1) ^ ((Pi.single 1 1 : Fin 2 → ℤ) 0) * X (μ + 2) ^ ((Pi.single 1 1 : Fin 2 → ℤ) 1) = X (μ + 2)
    rw [Pi.single_eq_same, Pi.single_eq_of_ne (by decide), zpow_one, zpow_zero, one_mul]

theorem pl_injective {μ ν : Fin 3} (h : pl μ = pl ν) : μ = ν := by
  by_contra hne
  have h1 : (Pi.single ν 1 : Fin 3 → ℝ) ∈ pl μ := R11.Ex.mem_pl.mpr (Pi.single_eq_of_ne hne _)
  rw [h, R11.Ex.mem_pl, Pi.single_eq_same] at h1
  exact one_ne_zero h1

/-- bases of the groups `T_a`: for the coordinate planes the obvious ones -/
theorem exists_bases : ∃ e : ∀ a : (F n).Orientation, (F n).Ta a ≃* Multiplicative (Fin 2 → ℤ), ∀ a μ, a.1 = pl μ →
    ((PauliCode.pgen (e a) 0 : (F n).Ta a) : T3) = X (μ + 1) ∧ ((PauliCode.pgen (e a) 1 : (F n).Ta a) : T3) = X (μ + 2) := by
  have h : ∀ a : (F n).Orientation, ∃ e : (F n).Ta a ≃* Multiplicative (Fin 2 → ℤ), ∀ μ, a.1 = pl μ →
      ((PauliCode.pgen e 0 : (F n).Ta a) : T3) = X (μ + 1) ∧ ((PauliCode.pgen e 1 : (F n).Ta a) : T3) = X (μ + 2) := by
    intro a
    by_cases ha : ∃ μ, a.1 = pl μ
    · obtain ⟨μ, hμ⟩ := ha
      refine ⟨(MulEquiv.subgroupCongr (Ta_eq n hμ)).trans (eH μ), fun μ' hμ' => ?_⟩
      obtain rfl : μ = μ' := pl_injective (hμ.symm.trans hμ')
      exact eH_symm μ
    · obtain ⟨e⟩ := PauliCode.nonempty_basis_Ta (code n) (F n) a
      exact ⟨e, fun μ hμ => absurd ⟨μ, hμ⟩ ha⟩
  choose e he using h
  exact ⟨e, he⟩

/-! ### the small closed loops -/

theorem sub_tr_smul {M : Type*} [AddCommGroup M] [Module (MonoidAlgebra ℤ T3) M] (k : Fin 3) (x : M) : x - tr (X k) • x = -(D k • x) := by
  rw [D_smul]; abel

theorem sub_tr_smul' (k : Fin 3) (ξ : LocDual T3 (St n)) : ξ - tr (X k) • ξ = -(D k • ξ) := sub_tr_smul k ξ

theorem exists_excitation' (e : Lat T3 (ZMod n)) (m : Fin 3 → Lat T3 (ZMod n)) (h : m 0 + m 1 + m 2 = 0) : ∃ ζ : LocDual T3 (St n), syE n ζ = e ∧ ∀ k, syM n k ζ = m k := by
  obtain ⟨ζ, h0, h1, h2, h3⟩ := exists_excitation n e _ _ _ h
  refine ⟨ζ, h0, fun k => ?_⟩
  fin_cases k
  · exact h1
  · exact h2
  · exact h3

theorem cmp_cube_X' (μ : Fin 3) : cmp n (μ, 0) (cube n) = D (μ + 1) • D (μ + 2) • δ n := by
  rw [cmp_cube_X]; fin_cases μ <;> rfl

/-- the cube term is the small closed loop of a pair of lineons (separated in the direction `μ`), which is mobile in the plane orthogonal to `μ` -/
theorem loop_cube (μ : Fin 3) : ∃ ξ u₁ u₂, (code n).IsLoop (X (μ + 1)) (X (μ + 2)) ξ u₁ u₂ (cubeL n) := by
  obtain ⟨n1, n2, n3, a1, a2, a3, a4, hall⟩ := fin3 μ
  obtain ⟨ξ, hE, hM⟩ := exists_excitation' n 0 (fun k => if k = μ then D μ • δ n else if k = μ + 1 then -(D μ • δ n) else 0) (by
    fin_cases μ <;> simp)
  let v₁ : Fin 3 → Lat T3 (ZMod n) := fun k => if k = μ then -(D (μ + 1) • δ n) else if k = μ + 1 then -(D μ • δ n) else 0
  let v₂ : Fin 3 → Lat T3 (ZMod n) := fun k => if k = μ + 2 then D μ • δ n else 0
  have v10 : v₁ μ = -(D (μ + 1) • δ n) := ite_eq_left rfl
  have v11 : v₁ (μ + 1) = -(D μ • δ n) := (ite_eq_right n1).trans (ite_eq_left rfl)
  have v12 : v₁ (μ + 2) = 0 := (ite_eq_right n2).trans (ite_eq_right n3)
  have v20 : v₂ μ = 0 := ite_eq_right n2.symm
  have v21 : v₂ (μ + 1) = 0 := ite_eq_right n3.symm
  have v22 : v₂ (μ + 2) = D μ • δ n := ite_eq_left rfl
  have m0 : syM n μ ξ = D μ • δ n := (hM μ).trans (ite_eq_left rfl)
  have m1 : syM n (μ + 1) ξ = -(D μ • δ n) := (hM _).trans ((ite_eq_right n1).trans (ite_eq_left rfl))
  have m2 : syM n (μ + 2) ξ = 0 := (hM _).trans ((ite_eq_right n2).trans (ite_eq_right n3))
  refine ⟨ξ, op n v₁ 0, op n v₂ 0, ?_, ?_, ?_⟩
  · refine ext_syndromes n ?_ fun k => ?_
    · rw [syE_creat, Ecr_apply, cmp_op_Z, cmp_op_Z, cmp_op_Z, sub_tr_smul', map_neg, map_smul, hE]
      simp only [Pi.zero_apply, smul_zero, add_zero, neg_zero]
    · rw [syM_creat, Mcr_apply, cmp_op_X, cmp_op_X, sub_tr_smul', map_neg, map_smul]
      rcases hall k with rfl | rfl | rfl
      · rw [v11, v12, m0, smul_zero, sub_zero, smul_neg]
      · rw [a1, a2, v12, v10, m1, smul_zero, zero_sub, smul_neg, smul_neg, D_comm]
      · rw [a3, a4, v10, v11, m2, smul_zero, neg_zero, smul_neg, smul_neg, D_comm μ (μ + 1), sub_self]
  · refine ext_syndromes n ?_ fun k => ?_
    · rw [syE_creat, Ecr_apply, cmp_op_Z, cmp_op_Z, cmp_op_Z, sub_tr_smul', map_neg, map_smul, hE]
      simp only [Pi.zero_apply, smul_zero, add_zero, neg_zero]
    · rw [syM_creat, Mcr_apply, cmp_op_X, cmp_op_X, sub_tr_smul', map_neg, map_smul]
      rcases hall k with rfl | rfl | rfl
      · rw [v21, v22, m0, smul_zero, zero_sub]
      · rw [a1, a2, v22, v20, m1, smul_zero, sub_zero, smul_neg, neg_neg]
      · rw [a3, a4, v20, v21, m2, smul_zero, smul_zero, smul_zero, sub_zero, neg_zero]
  · change cube n = _
    refine op_ext n fun κ => ⟨?_, ?_⟩
    · rw [cmp_cube_X', sub_tr_smul, sub_tr_smul, map_sub, map_neg, map_neg, map_smul, map_smul, cmp_op_X, cmp_op_X]
      rcases hall κ with rfl | rfl | rfl
      · rw [v10, v20, smul_zero, neg_zero, sub_zero, smul_neg, neg_neg, D_comm]
      · rw [a1, a2, v11, v21, smul_zero, neg_zero, sub_zero, smul_neg, neg_neg]
      · rw [a3, a4, v12, v22, smul_zero, neg_zero, zero_sub, neg_neg, D_comm]
    · rw [cmp_cube_Z, sub_tr_smul, sub_tr_smul, map_sub, map_neg, map_neg, map_smul, map_smul, cmp_op_Z, cmp_op_Z, Pi.zero_apply, smul_zero, smul_zero, sub_self]

theorem Ecr_eq (q : Lat T3 (Cell n)) (μ : Fin 3) : Ecr n q = D (μ + 1) • D (μ + 2) • tr (X (μ + 1))⁻¹ • tr (X (μ + 2))⁻¹ • cmp n (μ, 1) q +
    D (μ + 2) • D μ • tr (X (μ + 2))⁻¹ • tr (X μ)⁻¹ • cmp n (μ + 1, 1) q + D μ • D (μ + 1) • tr (X μ)⁻¹ • tr (X (μ + 1))⁻¹ • cmp n (μ + 2, 1) q := by
  rw [Ecr_apply]
  fin_cases μ
  · rfl
  · change _ = D 2 • D 0 • tr (X 2)⁻¹ • tr (X 0)⁻¹ • cmp n (1, 1) q + D 0 • D 1 • tr (X 0)⁻¹ • tr (X 1)⁻¹ • cmp n (2, 1) q + D 1 • D 2 • tr (X 1)⁻¹ • tr (X 2)⁻¹ • cmp n (0, 1) q
    abel
  · change _ = D 0 • D 1 • tr (X 0)⁻¹ • tr (X 1)⁻¹ • cmp n (2, 1) q + D 1 • D 2 • tr (X 1)⁻¹ • tr (X 2)⁻¹ • cmp n (0, 1) q + D 2 • D 0 • tr (X 2)⁻¹ • tr (X 0)⁻¹ • cmp n (1, 1) q
    abel

/-- the vertex term is the small closed loop of a pair of fractons -/
theorem loop_vertex (μ : Fin 3) : ∃ ξ u₁ u₂, (code n).IsLoop (X (μ + 1)) (X (μ + 2)) ξ u₁ u₂ (vertexL n μ) := by
  obtain ⟨n1, n2, n3, a1, a2, a3, a4, hall⟩ := fin3 μ
  obtain ⟨ξ, hE, hM⟩ := exists_excitation' n (-((tr (X μ)⁻¹ * tr (X (μ + 1))⁻¹ * tr (X (μ + 2))⁻¹ * D μ) • δ n)) 0 (by simp)
  have hM' : ∀ k, syM n k ξ = 0 := hM
  have c1 : ∀ κ f (μ' : Fin 3), cmp n (κ, 0) (ins n (μ', 1) f) = 0 := fun κ f μ' => cmp_ins_ne n (by simp) _
  refine ⟨ξ, ins n (μ + 2, 1) (tr (X (μ + 2))⁻¹ • δ n), ins n (μ + 1, 1) (tr (X (μ + 1))⁻¹ • δ n), ?_, ?_, ?_⟩
  · refine ext_syndromes n ?_ fun k => ?_
    · rw [syE_creat, Ecr_eq n _ μ, cmp_ins_ne n (by simp [n2.symm]), cmp_ins_ne n (by simp [n3.symm]), cmp_ins_same, sub_tr_smul', map_neg, map_smul, hE]
      simp only [smul_zero, zero_add, smul_neg, neg_neg, smul_smul]; congr 1; ring
    · rw [syM_creat, Mcr_apply, c1, c1, sub_tr_smul', map_neg, map_smul, hM', smul_zero, smul_zero, smul_zero, sub_zero, neg_zero]
  · refine ext_syndromes n ?_ fun k => ?_
    · rw [syE_creat, Ecr_eq n _ μ, cmp_ins_ne n (by simp [n1.symm]), cmp_ins_same, cmp_ins_ne n (by simp [n3]), sub_tr_smul', map_neg, map_smul, hE]
      simp only [smul_zero, zero_add, add_zero, smul_neg, neg_neg, smul_smul]; congr 1; ring
    · rw [syM_creat, Mcr_apply, c1, c1, sub_tr_smul', map_neg, map_smul, hM', smul_zero, smul_zero, smul_zero, sub_zero, neg_zero]
  · change leg n (μ + 1) - leg n (μ + 2) = _
    unfold leg
    rw [leg_eq, leg_eq, sub_tr_smul, sub_tr_smul, ← map_smul, ← map_smul, tr_smul_comm, tr_smul_comm]; abel

/-! ### the braiding of planons detects all sectors -/

/-- the sum of the violations over a plane -/
theorem sum_plane (f : Lat T3 (ZMod n)) (μ : Fin 3) (i : ℤ) : ∑ᶠ h : Hp μ, frac n (f ((h : T3) * X μ ^ i)) = frac n (pr n μ f i) := by
  have hfin : ∀ f : Lat T3 (ZMod n), (Function.support fun h : Hp μ => frac n (f ((h : T3) * X μ ^ i))).Finite := fun f => by
    refine (f.finite_support.preimage (f := fun h : Hp μ => (h : T3) * X μ ^ i) (fun a _ b _ hab => Subtype.ext (mul_right_cancel hab))).subset fun h hh h0 => hh ?_
    change frac n (f ((h : T3) * X μ ^ i)) = 0
    rw [show f ((h : T3) * X μ ^ i) = 0 from h0, map_zero]
  induction f using lat_induction with
  | h0 =>
    refine (finsum_eq_zero_of_forall_eq_zero fun h => map_zero (frac n)).trans ?_
    rw [map_zero]; exact (map_zero (frac n)).symm
  | hadd f f' hf hf' =>
    rw [map_add, add_apply, map_add, ← hf, ← hf', ← finsum_add_distrib (hfin f) (hfin f')]
    exact finsum_congr fun h => by rw [Lat.add_apply, map_add]
  | hs g v =>
    rw [pr_sg]
    by_cases hg : g.toAdd μ = i
    · have hmem : g * (X μ ^ i)⁻¹ ∈ Hp μ := by
        rw [mem_Hp, mul_apply]
        change g.toAdd μ + -((X μ ^ i).toAdd μ) = 0
        rw [X_zpow_apply, ite_eq_left rfl, hg, add_neg_cancel]
      rw [finsum_eq_single _ (⟨_, hmem⟩ : Hp μ), hg, Finsupp.single_eq_same]
      · congr 1
        change (Finsupp.single g v : T3 →₀ ZMod n) (g * (X μ ^ i)⁻¹ * X μ ^ i) = v
        rw [inv_mul_cancel_right, Finsupp.single_eq_same]
      · intro h hh
        have h1 : (Finsupp.single g v : T3 →₀ ZMod n) ((h : T3) * X μ ^ i) = 0 := Finsupp.single_eq_of_ne fun h2 => hh (Subtype.ext (by
          change (h : T3) = g * (X μ ^ i)⁻¹
          rw [← h2, mul_inv_cancel_right]))
        exact (congrArg (frac n) h1).trans (map_zero _)
    · rw [Finsupp.single_eq_of_ne (Ne.symm hg), map_zero]
      refine finsum_eq_zero_of_forall_eq_zero fun h => ?_
      have h1 : (Finsupp.single g v : T3 →₀ ZMod n) ((h : T3) * X μ ^ i) = 0 := Finsupp.single_eq_of_ne fun h2 => hg (by
        rw [← h2, mul_apply, X_zpow_apply, ite_eq_left rfl, mem_Hp.mp h.2, zero_add])
      exact (congrArg (frac n) h1).trans (map_zero _)

theorem hsum_plane {ζ : LocDual T3 (St n)} {l : St n} {f : Lat T3 (ZMod n)} (h : lf n f = gf ζ l) (μ : Fin 3) (i : ℤ) :
    PC4933.hsum (Hp μ) ζ (tr (X μ ^ i) • l) = frac n (pr n μ f i) := by
  rw [← sum_plane]
  unfold PC4933.hsum
  refine finsum_congr fun k => ?_
  have e : tr (k : T3) • tr (X μ ^ i) • l = tr ((k : T3) * X μ ^ i) • l := (tr_mul_smul (T := T3) (M := St n) (k : T3) (X μ ^ i) l).symm
  refine (congrArg (ζ : Dual (St n)) e).trans ?_
  rw [← gf_apply, ← h, lf_apply]

/-- **The X-cube code satisfies all hypotheses of `PauliCode.constraint_group_dual_braiding`**, and `C ≅ W₁ ≅ ℤ_n³`. -/
theorem xcube_code_satisfies_all : ∃ e : ∀ a : (F n).Orientation, (F n).Ta a ≃* Multiplicative (Fin 2 → ℤ),
    ((code n).theory bas emb emb_bas (hmob n) e).PlanonModular ∧
    Nonempty (((code n).theory bas emb emb_bas (hmob n) e).W₁ ≃+ ZMod n × ZMod n × ZMod n) ∧
    Nonempty (((code n).theory bas emb emb_bas (hmob n) e).C ≃+ ZMod n × ZMod n × ZMod n) := by
  obtain ⟨e, he⟩ := exists_bases n
  -- planon-modularity
  have hP : ((code n).theory bas emb emb_bas (hmob n) e).PlanonModular := by
    intro x hx
    obtain ⟨ζ, rfl⟩ := Submodule.mkQ_surjective _ x
    have h0 : Ψ₀ n ζ ≠ 0 := fun h => hx ((map_eq_zero_iff (Ψ n) (Ψ n).injective).mp h)
    obtain ⟨⟨μ, s⟩, hj⟩ : ∃ j, (Ψ₀ n ζ).1 j ≠ 0 := by
      by_contra hno; push Not at hno; exact h0 (R11.Ex.SV_ext n ιX (VX n) hno)
    obtain ⟨i, hi⟩ := Finsupp.ne_iff.mp hj
    -- a stabilizer `l`, small closed loop of an excitation `ξ`, whose translates in the plane detect `ζ`
    obtain ⟨l, ξ, u₁, u₂, hl, hne⟩ : ∃ (l : St n) (ξ : LocDual T3 (St n)) (u₁ u₂ : Lat T3 (Cell n)), (code n).IsLoop (X (μ + 1)) (X (μ + 2)) ξ u₁ u₂ l ∧
        PC4933.hsum (Hp μ) ζ l ≠ 0 := by
      have hf : ∀ v : ZMod n, v ≠ 0 → frac n v ≠ 0 := fun v hv h => hv ((injective_iff_map_eq_zero _).mp (frac_injective n) v h)
      fin_cases s
      · obtain ⟨ξ, u₁, u₂, h⟩ := loop_cube n μ
        refine ⟨_, _, _, _, h.tr (X μ ^ i), ?_⟩
        rw [hsum_plane n (lf_syE n ζ)]
        refine hf _ ?_
        rw [← Θ_zero (syE n) (syM n) (syM_sum n)]; exact hi
      · obtain ⟨ξ, u₁, u₂, h⟩ := loop_vertex n μ
        refine ⟨_, _, _, _, h.tr (X μ ^ i), ?_⟩
        rw [hsum_plane n (lf_syM n μ ζ)]
        refine hf _ ?_
        rw [← Θ_one (syE n) (syM n) (syM_sum n)]; exact hi
    obtain ⟨n1, n2, n3, -⟩ := fin3 μ
    -- the sector of `ξ` is a planon in the plane orthogonal to `μ`
    have hp0 : (code n).sector ξ ≠ 0 := fun h => hne (hl.hsum_eq_zero (H := Hp μ) (by rw [mem_Hp, X_apply, ite_eq_right n1.symm]) (by rw [mem_Hp, X_apply, ite_eq_right n2.symm]) h ζ)
    have hf1 : X (μ + 1) ∈ (stab ((code n).sector ξ) : Subgroup T3) := by
      rw [mem_stab, ← map_smul, eq_comm, ← sub_eq_zero, ← map_sub, ← hl.string₁]
      exact (code n).sector_eq_zero.mpr ⟨u₁, rfl⟩
    have hf2 : X (μ + 2) ∈ (stab ((code n).sector ξ) : Subgroup T3) := by
      rw [mem_stab, ← map_smul, eq_comm, ← sub_eq_zero, ← map_sub, ← hl.string₂]
      exact (code n).sector_eq_zero.mpr ⟨u₂, rfl⟩
    have hcomp : ∀ j, ιX j ≠ μ → (Ψ n ((code n).sector ξ)).1 j = 0 := comp_of_fix n fun ν hν => ⟨1, Nat.one_pos, by
      rw [pow_one, stab_Ψ]
      rcases (fin3 μ).2.2.2.2.2.2.2 ν with rfl | rfl | rfl
      · exact absurd rfl hν
      · exact hf1
      · exact hf2⟩
    obtain ⟨g1, g2⟩ := R11.Ex.planon_of n ιX (VX n) (fun h => hp0 ((map_eq_zero_iff (Ψ n) (Ψ n).injective).mp h)) hcomp
    let a : (F n).Orientation := ⟨pl μ, (code n).sector ξ, (isPlanon_iff n _).mpr g1, (orientation_eq n _).trans g2⟩
    have hpa : (code n).sector ξ ∈ (F n).planonModule a := Submodule.subset_span ⟨(isPlanon_iff n _).mpr g1, (orientation_eq n _).trans g2⟩
    refine ⟨a, ⟨_, hpa⟩, fun h => hne ?_⟩
    have hl' : (code n).IsLoop ((PauliCode.pgen (e a) 0 : (F n).Ta a) : T3) ((PauliCode.pgen (e a) 1 : (F n).Ta a) : T3) ξ u₁ u₂ l := by
      rw [(he a μ rfl).1, (he a μ rfl).2]; exact hl
    have h1 := (code n).braidingTheory_pair (F n) e a ⟨_, hpa⟩ hl' rfl ζ
    have h2 : PC4933.hsum ((F n).Ta a) ζ l = 0 := h1.symm.trans ((congrArg _ h).trans (map_zero _))
    rw [← Ta_eq n (a := a) (μ := μ) rfl]; exact h2
  -- `W₁`
  have hspan : ∀ {S : Type} [AddCommGroup S] [Module (MonoidAlgebra ℤ T3) S] (F : FusionTheory T3 S), ⨆ a, F.planonModule a = Submodule.span (MonoidAlgebra ℤ T3) {p | F.IsPlanon p} := by
    intro S _ _ F
    apply le_antisymm
    · exact iSup_le fun a => Submodule.span_mono fun p hp => hp.1
    · exact Submodule.span_le.mpr fun p hp => Submodule.mem_iSup_of_mem (⟨_, p, hp, rfl⟩ : F.Orientation) (Submodule.subset_span ⟨hp, rfl⟩)
  have hmap : Submodule.map (Ψ n).toLinearMap (⨆ a, (F n).planonModule a) = ⨆ a, (fus n ιX (VX n)).planonModule a := by
    rw [hspan, hspan, Submodule.map_span]; congr 1
    ext y; constructor
    · rintro ⟨p, hp, rfl⟩; exact (isPlanon_iff n p).mp hp
    · intro hy
      refine ⟨(Ψ n).symm y, (isPlanon_iff n _).mpr ?_, (Ψ n).apply_symm_apply y⟩
      rw [(Ψ n).apply_symm_apply]; exact hy
  have hW : ((code n).theory bas emb emb_bas (hmob n) e).W₁ ≃+ ZMod n × ZMod n × ZMod n :=
    ((Submodule.Quotient.equiv _ _ (Ψ n) hmap).toAddEquiv.trans (R11.Ex.W₁_equiv n ιX (VX n) (R11.Ex.VX_ax n))).trans (R11.Ex.VX_equiv n)
  obtain ⟨-, -, -, -, ⟨c⟩⟩ := (code n).constraint_group_dual_braiding bas emb emb_bas (hmob n) e hP
  exact ⟨e, hP, ⟨hW⟩, ⟨c.trans hW⟩⟩

end XC

#print axioms XC.xcube_code_satisfies_all
