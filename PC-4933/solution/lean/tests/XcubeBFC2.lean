import XcubeBFC

/-!
# The X-cube model, part 7: the X-cube complex as a `NondegBFC`; its fusion module is the one of [W, Sec. V]
-/

open Module PC4933 CategoryTheory

noncomputable section

set_option linter.unusedSectionVars false

namespace XC

open R11.Ex (T3 X L sh aug SV VX ιX JX)

variable (n : ℕ) [NeZero n] {E : Type} [AddCommGroup E] (c : Coeff E)

/-! ### general facts on complexes -/

theorem exactAt_of_elt (F : Cplx T3) (i : ℤ) (h : ∀ x : F.X i, (F.d i (i - 1)).hom x = 0 → ∃ y : F.X (i + 1), (F.d (i + 1) i).hom y = x) : F.ExactAt i := by
  refine (F.exactAt_iff' (i + 1) i (i - 1) (by rw [ChainComplex.prev]) (by rw [ChainComplex.next])).mpr ?_
  exact (ShortComplex.moduleCat_exact_iff _).mpr h

theorem exactAt_of_subsingleton (F : Cplx T3) (i : ℤ) (h : Subsingleton (F.X i)) : F.ExactAt i :=
  exactAt_of_elt F i fun x _ => ⟨0, by rw [Subsingleton.elim x 0, map_zero]⟩

/-! ### the terms of the complex -/

theorem equiv_Gen : Nonempty (Gen n ≃ₗ[MonoidAlgebra ℤ T3] (Fin 3 → Rn T3 n)) := by
  obtain ⟨e⟩ := exists_equiv_Rn (T := T3) n
  let f : Gen n →ₗ[MonoidAlgebra ℤ T3] (Fin 3 → Rn T3 n) := LinearMap.pi ![e.symm.toLinearMap ∘ₗ LinearMap.fst _ _ _, e.symm.toLinearMap ∘ₗ LinearMap.fst _ _ _ ∘ₗ LinearMap.snd _ _ _,
    e.symm.toLinearMap ∘ₗ LinearMap.snd _ _ _ ∘ₗ LinearMap.snd _ _ _]
  refine ⟨LinearEquiv.ofBijective f ⟨fun x y h => ?_, fun v => ⟨(e (v 0), e (v 1), e (v 2)), ?_⟩⟩⟩
  · exact Prod.ext (e.symm.injective (congrFun h 0)) (Prod.ext (e.symm.injective (congrFun h 1)) (e.symm.injective (congrFun h 2)))
  · funext k
    fin_cases k
    · exact e.symm_apply_apply (v 0)
    · exact e.symm_apply_apply (v 1)
    · exact e.symm_apply_apply (v 2)

theorem equiv_Op : Nonempty (Lat T3 (Cell n) ≃ₗ[MonoidAlgebra ℤ T3] (Fin 6 → Rn T3 n)) := by
  obtain ⟨e⟩ := exists_equiv_Rn (T := T3) n
  let φ : Fin 6 ≃ JX := (finProdFinEquiv (m := 3) (n := 2)).symm
  let f : Lat T3 (Cell n) →ₗ[MonoidAlgebra ℤ T3] (Fin 6 → Rn T3 n) := LinearMap.pi fun k => e.symm.toLinearMap ∘ₗ cmp n (φ k)
  have hf : ∀ q k, f q k = e.symm (cmp n (φ k) q) := fun q k => rfl
  refine ⟨LinearEquiv.ofBijective f ⟨fun x y h => op_ext n fun μ => ⟨?_, ?_⟩, fun v => ⟨op n (fun μ => e (v (φ.symm (μ, 0)))) (fun μ => e (v (φ.symm (μ, 1)))), ?_⟩⟩⟩
  · have := congrFun h (φ.symm (μ, 0))
    rw [hf, hf, φ.apply_symm_apply] at this; exact e.symm.injective this
  · have := congrFun h (φ.symm (μ, 1))
    rw [hf, hf, φ.apply_symm_apply] at this; exact e.symm.injective this
  · funext k
    obtain ⟨⟨μ, s⟩, rfl⟩ := φ.symm.surjective k
    rw [hf, φ.apply_symm_apply]
    fin_cases s
    · exact (congrArg e.symm (cmp_op_X n _ _ μ)).trans (e.symm_apply_apply _)
    · exact (congrArg e.symm (cmp_op_Z n _ _ μ)).trans (e.symm_apply_apply _)

theorem cplx_cases {p : ℤ → Prop} (h0 : p 0) (h1 : p 1) (h2 : p (-1)) (h3 : ∀ i, Subsingleton ((cplx n).X i) → p i) (i : ℤ) : p i := by
  by_cases e0 : i = 0
  · rw [e0]; exact h0
  by_cases e1 : i = 1
  · rw [e1]; exact h1
  by_cases e2 : i = -1
  · rw [e2]; exact h2
  exact h3 i (subsingleton_CX n i e0 e1 e2)

theorem cplx_tame : Tame (cplx n) := by
  refine Or.inl ⟨n, NeZero.pos n, cplx_cases n ⟨6, equiv_Op n⟩ ⟨3, equiv_Gen n⟩ ⟨3, equiv_Gen n⟩ fun i hi => ⟨0, ?_⟩⟩
  exact ⟨LinearEquiv.ofBijective (0 : (cplx n).X i →ₗ[MonoidAlgebra ℤ T3] (Fin 0 → Rn T3 n)) ⟨fun x y _ => Subsingleton.elim x y, fun v => ⟨0, Subsingleton.elim _ _⟩⟩⟩

theorem finite_X (i : ℤ) : Module.Finite (MonoidAlgebra ℤ T3) ((cplx n).X i) := by
  have hA : Module.Finite (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) := PauliCode.finite_lat
  have hO : Module.Finite (MonoidAlgebra ℤ T3) (Lat T3 (Cell n)) := PauliCode.finite_lat
  have hG : Module.Finite (MonoidAlgebra ℤ T3) (Gen n) := by
    let f : Lat T3 (Cell n) →ₗ[MonoidAlgebra ℤ T3] Gen n := (cmp n (0, 0)).prod ((cmp n (1, 0)).prod (cmp n (2, 0)))
    refine Module.Finite.of_surjective f fun x => ⟨op n ![x.1, x.2.1, x.2.2] 0, ?_⟩
    exact Prod.ext (cmp_op_X n _ _ 0) (Prod.ext (cmp_op_X n _ _ 1) (cmp_op_X n _ _ 2))
  refine cplx_cases n (p := fun i => Module.Finite (MonoidAlgebra ℤ T3) ((cplx n).X i)) ?_ hG hG (fun i hi => ?_) i
  · exact PauliCode.finite_lat (V := Cell n)
  · exact ⟨⟨∅, Subsingleton.elim _ _⟩⟩

theorem n_smul_X (i : ℤ) (x : (cplx n).X i) : n • x = 0 := by
  have hA : ∀ (V : Type) [AddCommGroup V] (_ : ∀ v : V, n • v = 0) (x : Lat T3 V), n • x = 0 := fun V _ hV x => Lat.ext fun g => hV (x g)
  have h1 : ∀ v : ZMod n, n • v = 0 := fun v => by rw [nsmul_eq_mul, ZMod.natCast_self, zero_mul]
  have hG : ∀ x : Gen n, n • x = 0 := fun x => Prod.ext (hA _ h1 _) (Prod.ext (hA _ h1 _) (hA _ h1 _))
  revert x
  refine cplx_cases n (p := fun i => ∀ x : (cplx n).X i, n • x = 0) ?_ hG hG (fun i hi x => Subsingleton.elim _ _) i
  exact hA (Cell n) fun v => funext fun j => h1 (v j)

theorem isNoetherianRing_R : IsNoetherianRing (MonoidAlgebra ℤ T3) := by
  have := R11.Ex.fgT
  exact Algebra.FiniteType.isNoetherianRing ℤ _

/-! ### exactness -/

theorem exact_one : (cplx n).ExactAt 1 := exactAt_of_elt _ 1 fun x h => ⟨0, by
  have h1 : d₁ n x = 0 := (cplx_d₁ n x).symm.trans h
  rw [map_zero]; exact ((injective_iff_map_eq_zero _).mp (d₁_injective n) x h1).symm⟩

theorem exact_zero : (cplx n).ExactAt 0 := exactAt_of_elt _ 0 fun q h => by
  obtain ⟨x, hx⟩ := exact₀ n q ((cplx_d₀ n q).symm.trans h)
  exact ⟨x, (cplx_d₁ n x).trans hx⟩

/-! ### the nondegenerate braided fusion complex -/

theorem isIso_lamX (i : ℤ) : IsIso (lamX n c i) := by
  by_cases e0 : i = 0
  · subst e0; exact (ConcreteCategory.isIso_iff_bijective _).mpr (lam₀_bijective n c)
  by_cases e1 : i = 1
  · subst e1; exact (ConcreteCategory.isIso_iff_bijective _).mpr (lam₁_bijective n c)
  by_cases e2 : i = -1
  · subst e2; exact (ConcreteCategory.isIso_iff_bijective _).mpr (lam₁_bijective n c)
  have h1 := subsingleton_CX n i e0 e1 e2
  have h2 := subsingleton_dual n (E := E) i (subsingleton_CX n (-i) (by omega) (by omega) (by omega))
  exact (ConcreteCategory.isIso_iff_bijective _).mpr ⟨fun x y _ => Subsingleton.elim x y, fun y => ⟨0, Subsingleton.elim _ _⟩⟩

/-- **The X-cube complex is a nondegenerate braided fusion complex**, for every coefficient group `E` as in `BFC.lean` (`ℚ/ℤ` or `ℝ/ℤ`). -/
def bfc : NondegBFC T3 E where
  F := cplx n
  tame := cplx_tame n
  exact_pos i hi := by
    by_cases h1 : i = 1
    · rw [h1]; exact exact_one n
    · exact exactAt_of_subsingleton _ i (subsingleton_CX n i (by omega) h1 (by omega))
  exact_lt i hi := exactAt_of_subsingleton _ i (subsingleton_CX n i (by omega) (by omega) (by omega))
  homology_fg i := by
    have := isNoetherianRing_R
    have := finite_X n i
    obtain ⟨σ, hσ, -⟩ := homology_elt (cplx n) (a := i + 1) (b := i) (c := i - 1) rfl (by omega)
    exact Module.Finite.of_surjective σ hσ
  homology_torsion i x := by
    obtain ⟨σ, hσ, -⟩ := homology_elt (cplx n) (a := i + 1) (b := i) (c := i - 1) rfl (by omega)
    obtain ⟨z, rfl⟩ := hσ x
    exact ⟨n, NeZero.pos n, by rw [← map_nsmul, show n • z = 0 from Subtype.ext (n_smul_X n i z), map_zero]⟩
  lam := lam n c
  exact_zero := exact_zero n
  quasiIso := by
    have : ∀ i, IsIso ((lam n c).f i) := isIso_lamX n c
    have : IsIso (lam n c) := HomologicalComplex.Hom.isIso_of_components (lam n c)
    infer_instance

/-! ### the fusion module -/

/-- the class of a syndrome -/
def Θ' : Gen n →ₗ[MonoidAlgebra ℤ T3] SV n ιX (VX n) :=
  Θ (LinearMap.fst _ _ _) ![LinearMap.fst (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n)) ∘ₗ LinearMap.snd _ _ _ - LinearMap.snd _ _ _ ∘ₗ LinearMap.snd _ _ _,
    LinearMap.snd _ _ _ ∘ₗ LinearMap.snd _ _ _, -(LinearMap.fst _ _ _ ∘ₗ LinearMap.snd _ _ _)] (fun x => by
      change (x.2.1 - x.2.2) + x.2.2 + -x.2.1 = 0
      abel)

theorem Θ'_eq_zero (y : Gen n) : Θ' n y = 0 ↔ ∃ q, d₀ n q = y := by
  unfold Θ'; rw [Θ_eq_zero]
  constructor
  · rintro ⟨⟨q₀, q₁, q₂, hE⟩, p₀, p₁, p₂, -, h1, h2⟩
    change y.1 = _ at hE
    change y.2.2 = _ at h1
    change -y.2.1 = _ at h2
    have hinv : ∀ (g : T3) (f : Lat T3 (ZMod n)), tr g⁻¹ • tr g • f = f := fun g f => by rw [← tr_mul_smul, inv_mul_cancel, tr_one_smul]
    refine ⟨op n ![-p₀, -p₁, -p₂] ![tr (X 2) • tr (X 1) • q₀, tr (X 0) • tr (X 2) • q₁, tr (X 1) • tr (X 0) • q₂], ?_⟩
    rw [d₀_apply]
    refine Prod.ext ?_ (Prod.ext ?_ ?_)
    · change Ecr n _ = y.1
      rw [Ecr_apply, cmp_op_Z, cmp_op_Z, cmp_op_Z, hE]
      change D 1 • D 2 • tr (X 1)⁻¹ • tr (X 2)⁻¹ • tr (X 2) • tr (X 1) • q₀ + D 2 • D 0 • tr (X 2)⁻¹ • tr (X 0)⁻¹ • tr (X 0) • tr (X 2) • q₁ +
        D 0 • D 1 • tr (X 0)⁻¹ • tr (X 1)⁻¹ • tr (X 1) • tr (X 0) • q₂ = _
      rw [hinv, hinv, hinv, hinv, hinv, hinv]
    · change -(Mcr n 2 _) = y.2.1
      rw [Mcr_apply, cmp_op_X, cmp_op_X, ← neg_neg y.2.1, h2]
      change -(D 0 • (-p₀) - D 1 • (-p₁)) = _
      rw [smul_neg, smul_neg]; abel
    · change Mcr n 1 _ = y.2.2
      rw [Mcr_apply, cmp_op_X, cmp_op_X, h1]
      change D 2 • (-p₂) - D 0 • (-p₀) = _
      rw [smul_neg, smul_neg]; abel
  · rintro ⟨q, rfl⟩
    refine ⟨⟨_, _, _, Ecr_apply n q⟩, -cmp n (0, 0) q, -cmp n (1, 0) q, -cmp n (2, 0) q, ?_, ?_, ?_⟩
    · change -(D 0 • cmp n (0, 0) q - D 1 • cmp n (1, 0) q) - (D 2 • cmp n (2, 0) q - D 0 • cmp n (0, 0) q) = _
      rw [smul_neg, smul_neg]; abel
    · change D 2 • cmp n (2, 0) q - D 0 • cmp n (0, 0) q = _
      rw [smul_neg, smul_neg]; abel
    · change - -(D 0 • cmp n (0, 0) q - D 1 • cmp n (1, 0) q) = _
      rw [smul_neg, smul_neg]; abel

theorem Θ'_surjective : Function.Surjective (Θ' n) := Θ_surjective _ _ _ fun e m₀ m₁ m₂ h => ⟨(e, -m₂, m₁), rfl, by
  change -m₂ - m₁ = m₀
  have : m₀ = -(m₁ + m₂) := by rw [eq_neg_iff_add_eq_zero, ← h]; abel
  rw [this]; abel, rfl, neg_neg m₂⟩

/-- **The fusion module `H_{-1}` of the X-cube complex is the fusion module of [W, Sec. V].** -/
theorem exists_homology_equiv : Nonempty ((bfc n c).F.homology (-1) ≃ₗ[MonoidAlgebra ℤ T3] SV n ιX (VX n)) := by
  obtain ⟨σ, hσ, hσ0⟩ := homology_elt (cplx n) (a := 0) (b := -1) (c := -2) rfl rfl
  -- every syndrome is a cycle
  have hker : ∀ x : Gen n, x ∈ LinearMap.ker ((cplx n).d (-1) (-2)).hom := fun x => by
    have := subsingleton_CX n (-2) (by decide) (by decide) (by decide)
    exact Subsingleton.elim _ _
  let j : Gen n →ₗ[MonoidAlgebra ℤ T3] LinearMap.ker ((cplx n).d (-1) (-2)).hom := LinearMap.codRestrict _ (LinearMap.id (M := Gen n)) hker
  let τ : Gen n →ₗ[MonoidAlgebra ℤ T3] (cplx n).homology (-1) := σ ∘ₗ j
  have hτ : Function.Surjective τ := hσ.comp fun z => ⟨z.1, Subtype.ext rfl⟩
  have hτ0 : LinearMap.ker τ = LinearMap.ker (Θ' n) := by
    ext y
    rw [LinearMap.mem_ker, LinearMap.mem_ker, Θ'_eq_zero]
    refine (hσ0 (j y)).trans ⟨?_, ?_⟩
    · rintro ⟨q, hq⟩; exact ⟨q, (cplx_d₀ n q).symm.trans hq⟩
    · rintro ⟨q, hq⟩; exact ⟨q, (cplx_d₀ n q).trans hq⟩
  exact ⟨((τ.quotKerEquivOfSurjective hτ).symm.trans (Submodule.quotEquivOfEq _ _ hτ0)).trans ((Θ' n).quotKerEquivOfSurjective (Θ'_surjective n))⟩

/-- **The hypotheses of Theorem A are satisfied by the X-cube model**, for every `n ≥ 1`, with `ℝ/ℤ` and with `ℚ/ℤ` as coefficients: the X-cube complex is a nondegenerate braided
fusion complex, its fusion module `H_{-1}` is the module of sectors of the X-cube p-theory of [W, Sec. V], this theory is planon-modular, and `C ≅ W₁ ≅ ℤ_n³`. -/
theorem xcube_bfc_satisfies_all :
    (∃ B : NondegBFC T3 RZ, B.F = cplx n ∧ Nonempty (B.F.homology (-1) ≃ₗ[MonoidAlgebra ℤ T3] SV n ιX (VX n))) ∧
    (∃ B : NondegBFC T3 QZ, B.F = cplx n ∧ Nonempty (B.F.homology (-1) ≃ₗ[MonoidAlgebra ℤ T3] SV n ιX (VX n))) ∧
    (R11.Ex.xcube n).PlanonModular ∧ Nonempty ((R11.Ex.xcube n).C ≃+ (R11.Ex.xcube n).W₁) ∧ Nonempty ((R11.Ex.xcube n).W₁ ≃+ ZMod n × ZMod n × ZMod n) := by
  obtain ⟨cR⟩ := exists_coeffRZ
  obtain ⟨e⟩ := exists_homology_equiv n cR
  -- the conclusion from the theorem for complexes (`T' = T`)
  obtain ⟨-, -, -, -, h⟩ := (bfc n cR).dual_of_coarsening cR (Coarsening.refl T3 (SV n ιX (VX n))) e (R11.Ex.xcube n) (R11.Ex.xcube_modular n)
  exact ⟨⟨bfc n cR, rfl, exists_homology_equiv n cR⟩, ⟨bfc n coeffQZ, rfl, exists_homology_equiv n coeffQZ⟩, R11.Ex.xcube_modular n, h,
    ⟨(R11.Ex.W₁_equiv n ιX (VX n) (R11.Ex.VX_ax n)).trans (R11.Ex.VX_equiv n)⟩⟩

end XC

#print axioms XC.xcube_bfc_satisfies_all
