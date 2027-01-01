import PC4933.Theorem5
import Mathlib.Analysis.Real.Sqrt

/-!
Referee R11, file C.  Small tests of the definitions of `Defs.lean`, for arbitrary fusion theories and p-theories.
-/

open Module PC4933

noncomputable section

namespace R11.Sanity

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]

section F
variable (F : FusionTheory T S)

/-- `T_x` for `x = 0` is all of `T`, and `T ≅ ℤ³` -/
theorem stab_zero : (stab (0 : S) : Subgroup T) = ⊤ := by
  rw [eq_top_iff]; intro g _; rw [mem_stab, smul_zero]

/-- `0` is not a planon (it is "fully mobile") -/
theorem not_planon_zero : ¬ F.IsPlanon 0 := by
  intro h
  have h1 := (F.isPlanon_iff 0).mp h
  have := F.free_T
  have := F.finite_T
  change finrank ℝ (F.spanR (stab (0 : S))) = 2 at h1
  rw [F.finrank_spanR, stab_zero] at h1
  have e : lat (⊤ : Subgroup T) = ⊤ := by ext x; exact ⟨fun _ => trivial, fun _ => trivial⟩
  rw [e, finrank_top, finrank_eq_card_basis F.basis, Fintype.card_fin] at h1
  omega

/-- [W, Prop. A.7]: every nonzero element of `S_a` is an `a`-oriented planon -/
theorem planon_of_mem {a : F.Orientation} {p : S} (hp : p ∈ F.planonModule a) (h0 : p ≠ 0) : F.IsPlanon p ∧ F.orientation p = a.1 := by
  have hle : a.1 ≤ F.orientation p := by rw [← F.spanR_Ta a]; exact F.spanR_mono (F.Ta_le_stab hp)
  have h2 := Submodule.finrank_mono hle
  rw [F.finrank_plane a] at h2
  have h3 := FusionTheory.finrank_le_three (F.orientation p)
  have h4 : finrank ℝ (F.orientation p) ≠ 3 := fun h => h0 (F.eq_zero_of_finrank h)
  have h5 : finrank ℝ (F.orientation p) = 2 := by omega
  exact ⟨(F.isPlanon_iff p).mpr h5, (Submodule.eq_of_le_of_finrank_eq hle (by rw [F.finrank_plane a, h5])).symm⟩

/-- `S_a ≠ 0` for every `a ∈ 𝒜`, and `S_a ∩ S_b = 0` for `a ≠ b` -/
theorem planonModule_ne_bot (a : F.Orientation) : F.planonModule a ≠ ⊥ := by
  obtain ⟨p, hp, h⟩ := a.2
  intro hbot
  have h1 : p ∈ F.planonModule a := Submodule.subset_span ⟨hp, h⟩
  rw [hbot, Submodule.mem_bot] at h1
  exact not_planon_zero F (h1 ▸ hp)

theorem planonModule_inf {a b : F.Orientation} (hab : a ≠ b) : F.planonModule a ⊓ F.planonModule b = ⊥ := by
  rw [eq_bot_iff]
  rintro p ⟨ha, hb⟩
  by_contra h0
  have h0' : p ≠ 0 := fun h => h0 (h ▸ Submodule.zero_mem _)
  exact hab (Subtype.ext ((planon_of_mem F ha h0').2.symm.trans (planon_of_mem F hb h0').2))

/-- if every sector is fixed by one and the same subgroup `H ≅ ℤ²` of `T`, then `W₁ = 0` -/
theorem W₁_eq_zero (H : Subgroup T) (hH : Nonempty (H ≃* Multiplicative (Fin 2 → ℤ))) (h : ∀ x : S, ∀ g ∈ H, tr g • x = x) :
    Subsingleton F.W₁ := by
  have := F.free_T
  have := F.finite_T
  have hr : finrank ℝ (F.spanR H) = 2 := by rw [F.finrank_spanR]; exact finrank_lat hH.some
  have key : ⨆ a, F.planonModule a = ⊤ := by
    rw [eq_top_iff]
    intro x _
    by_cases h0 : x = 0
    · rw [h0]; exact Submodule.zero_mem _
    · have hle : F.spanR H ≤ F.orientation x := F.spanR_mono (fun g hg => h x g hg)
      have h2 := Submodule.finrank_mono hle
      have h3 := FusionTheory.finrank_le_three (F.orientation x)
      have h4 : finrank ℝ (F.orientation x) ≠ 3 := fun h => h0 (F.eq_zero_of_finrank h)
      have hp : F.IsPlanon x := (F.isPlanon_iff x).mpr (by omega)
      exact Submodule.mem_iSup_of_mem (⟨_, x, hp, rfl⟩ : F.Orientation) (Submodule.subset_span ⟨hp, rfl⟩)
  exact ⟨fun u v => by
    obtain ⟨x, rfl⟩ := Submodule.mkQ_surjective _ u
    obtain ⟨y, rfl⟩ := Submodule.mkQ_surjective _ v
    rw [← sub_eq_zero, ← map_sub]
    exact (Submodule.Quotient.mk_eq_zero _).mpr (key ▸ Submodule.mem_top)⟩

/-- `η_basis` for ONE basis gives [W, Def. A.1, 5.] for EVERY generating triple -/
theorem every_triple (t : Fin 3 → T) (ht : Subgroup.closure (Set.range t) = ⊤) :
    LinearIndependent ℝ (fun i => F.η (Additive.ofMul (t i))) ∧ Submodule.span ℝ (Set.range fun i => F.η (Additive.ofMul (t i))) = ⊤ := by
  set N := Submodule.span ℝ (Set.range fun i => F.η (Additive.ofMul (t i))) with hN
  have h1 : ∀ g : T, F.eta g ∈ N := by
    intro g
    have hg : g ∈ Subgroup.closure (Set.range t) := ht ▸ Subgroup.mem_top g
    induction hg using Subgroup.closure_induction with
    | mem g hg => obtain ⟨i, rfl⟩ := hg; exact Submodule.subset_span ⟨i, rfl⟩
    | one => change F.η 0 ∈ N; rw [map_zero]; exact Submodule.zero_mem _
    | mul g h _ _ hg hh => rw [F.eta_mul]; exact Submodule.add_mem _ hg hh
    | inv g _ hg => rw [F.eta_inv]; exact Submodule.neg_mem _ hg
  let B : Basis (Fin 3) ℝ (Fin 3 → ℝ) := basisOfLinearIndependentOfCardEqFinrank F.η_basis (by simp)
  have hB : (B : Fin 3 → (Fin 3 → ℝ)) = F.η ∘ F.basis := coe_basisOfLinearIndependentOfCardEqFinrank F.η_basis _
  have h2 : N = ⊤ := by
    rw [eq_top_iff, ← B.span_eq, Submodule.span_le, hB]
    rintro _ ⟨i, rfl⟩
    exact h1 (F.basis i).toMul
  exact ⟨linearIndependent_of_top_le_span_of_card_eq_finrank h2.ge (by simp), h2⟩

/-- `η` is injective ([W, Def. A.1, 4.]) -/
theorem η_injective : Function.Injective F.η := eta_injective F.basis F.η F.η_basis

/-- a unit normal vector `n̂_a` as in [W, Def. A.12] exists for every orientation, so leaving it out of the structure loses nothing -/
theorem exists_normal (a : F.Orientation) : ∃ nh : Fin 3 → ℝ, ∑ i, nh i ^ 2 = 1 ∧ ∀ v ∈ a.1, ∑ i, nh i * v i = 0 := by
  have hlt : a.1 < ⊤ := by
    rw [lt_top_iff_ne_top]; intro h
    have h2 := F.finrank_plane a
    rw [h, finrank_top, finrank_fin_fun] at h2; omega
  obtain ⟨ℓ, hℓ, hV⟩ := Submodule.exists_le_ker_of_lt_top a.1 hlt
  let c : Fin 3 → ℝ := fun i => ℓ (Pi.single i 1)
  have hℓc : ∀ v, ℓ v = ∑ i, c i * v i := by
    intro v
    conv_lhs => rw [← Finset.univ_sum_single v, map_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    have : (Pi.single i (v i) : Fin 3 → ℝ) = v i • Pi.single i 1 := by rw [← Pi.single_smul, smul_eq_mul, mul_one]
    rw [this, map_smul, smul_eq_mul, mul_comm]
  have hpos : 0 < ∑ i, c i ^ 2 := by
    refine lt_of_le_of_ne (Finset.sum_nonneg fun i _ => sq_nonneg _) fun h => hℓ ?_
    have h1 := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg (c i))).mp h.symm
    refine LinearMap.ext fun v => ?_
    rw [hℓc, LinearMap.zero_apply]
    exact Finset.sum_eq_zero fun i hi => by rw [pow_eq_zero_iff (two_ne_zero)|>.mp (h1 i hi), zero_mul]
  refine ⟨fun i => c i / Real.sqrt (∑ i, c i ^ 2), ?_, fun v hv => ?_⟩
  · simp only [div_pow, Real.sq_sqrt hpos.le]
    rw [← Finset.sum_div, div_self hpos.ne']
  · have h1 : ℓ v = 0 := hV hv
    rw [hℓc] at h1
    have : ∑ i, c i / Real.sqrt (∑ i, c i ^ 2) * v i = (∑ i, c i * v i) / Real.sqrt (∑ i, c i ^ 2) := by
      rw [Finset.sum_div]; exact Finset.sum_congr rfl fun i _ => by ring
    rw [this, h1, zero_div]

/-- `S^⋆` is stable under the action `(g φ)(y) = φ(g⁻¹ y)`, so "isomorphism of `T`-modules" in the hypothesis makes sense -/
theorem localDual_stable (t g : T) (φ : S →+ QZ) (hφ : φ ∈ localDual S t) :
    (AddMonoidHom.mk' (fun y => φ (tr g⁻¹ • y)) (fun x y => by rw [smul_add, map_add])) ∈ localDual S t := by
  intro y
  refine (hφ (tr g⁻¹ • y)).subset fun k hk h => hk ?_
  change φ (tr g⁻¹ • tr (t ^ k) • y) = 0
  rw [smul_comm]; exact h

end F

section P
variable (P : PTheory T S)

/-- if there are no planons, a planon-modular p-theory has `S = 0` -/
theorem trivial_of_no_planon (hP : P.PlanonModular) (h : ∀ p : S, ¬ P.IsPlanon p) : ∀ x : S, x = 0 := by
  intro x
  by_contra hx
  obtain ⟨a, -⟩ := hP x hx
  obtain ⟨p, hp, -⟩ := a.2
  exact h p hp

/-- a `b`-planon is transparent for the `a`-planons if `a ≠ b` ([W, Prop. A.13]) -/
theorem planon_transparent {a b : P.Orientation} (hab : b ≠ a) {p : S} (hp : p ∈ P.planonModule b) : p ∈ P.K a := by
  obtain ⟨g, hg, hga⟩ := P.exists_transverse (a := a) (b := b) (Ne.symm hab)
  refine P.mem_K_of_transverse a hga ?_
  rw [P.mem_Ta.mp hg p hp, sub_self]; exact Submodule.zero_mem _

/-- the class of `x` in `C` is zero, and an element of `Q` is realized by a sector iff its class in `C` is zero ([W, p. 15]) -/
theorem C_mk_eq_zero (q : P.Q) : (LinearMap.range P.π).mkQ q = 0 ↔ ∃ x : S, ∀ a, q a = (P.K a).mkQ x := by
  rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
  constructor
  · rintro ⟨x, rfl⟩; exact ⟨x, fun a => rfl⟩
  · rintro ⟨x, hx⟩; exact ⟨x, funext fun a => (hx a).symm⟩

/-- [W, p. 14]: planon-modular iff `π` is injective -/
theorem modular_iff : P.PlanonModular ↔ Function.Injective P.π := by
  rw [injective_iff_map_eq_zero]
  constructor
  · intro hP x hx
    by_contra h0
    obtain ⟨a, p, hp⟩ := hP x h0
    have h1 : (P.K a).mkQ x = 0 := congrFun hx a
    rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h1
    exact hp (h1 p)
  · intro h x hx
    by_contra hno
    push Not at hno
    exact hx (h x (funext fun a => (Submodule.Quotient.mk_eq_zero _).mpr fun p => hno a p))

/-- `S = 0` is allowed; then everything is zero -/
theorem zero_case [Subsingleton S] : IsEmpty P.Orientation ∧ Subsingleton P.C ∧ Subsingleton P.W₁ := by
  have h : IsEmpty P.Orientation := ⟨fun a => by
    obtain ⟨p, hp, -⟩ := a.2
    exact not_planon_zero P.toFusionTheory (Subsingleton.elim p 0 ▸ hp)⟩
  have hQ : Subsingleton P.Q := ⟨fun q q' => funext fun a => (h.false a).elim⟩
  exact ⟨h, (Submodule.mkQ_surjective (LinearMap.range P.π)).subsingleton, (Submodule.mkQ_surjective (⨆ a, P.planonModule a)).subsingleton⟩

/-- Lemma 2(2) of `solution.md` for every planon-modular p-theory: finiteness does not need the hypothesis `S ≅ S^⋆` -/
theorem finite_without_duality (hP : P.PlanonModular) : Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ := by
  classical
  have hfin := P.finite_orientation hP
  have : Fintype P.Orientation := Fintype.ofFinite _
  have := P.fg_T
  have := P.fg
  have hD := (P.coreData hP).finite_D P.n_pos P.n_smul
  exact ⟨hfin, (P.coreData hP).finite_C hD, (P.coreData hP).finite_W hD⟩

open CoreData in
/-- The hypothesis `ht` of the main theorem follows from the others: if `S ≅ S^⋆` along `t`, then `t` lies in none of the planes. -/
theorem transverse_of_dual (hP : P.PlanonModular) (t : T) (Φ : S ≃+ localDual S t)
    (hΦ : ∀ (g : T) (x y : S), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) (a : P.Orientation) : P.η (Additive.ofMul t) ∉ a.1 := by
  classical
  intro hta
  have : Fintype P.Orientation := @Fintype.ofFinite _ (P.finite_orientation hP)
  obtain ⟨m, hm, hmt⟩ := P.exists_pow_Ta (a := a) (u := t) hta
  -- a functional that is local along `t` vanishes on `S_a`, because a power of `t` fixes `S_a`
  have h1 : ∀ φ ∈ localDual S t, ∀ p ∈ P.planonModule a, φ p = 0 := by
    intro φ hφ p hp
    by_contra h0
    have hinj : Function.Injective (fun k : ℤ => (m : ℤ) * k) := fun i j h =>
      mul_left_cancel₀ (show (m : ℤ) ≠ 0 by exact_mod_cast hm.ne') h
    refine (Set.infinite_range_of_injective hinj) ((hφ p).subset ?_)
    rintro _ ⟨k, rfl⟩
    change φ (tr (t ^ ((m : ℤ) * k)) • p) ≠ 0
    rw [zpow_mul, zpow_natCast, P.mem_Ta.mp ((P.Ta a).zpow_mem hmt k) p hp]; exact h0
  have adj : ∀ (s : Finset P.Orientation) (g : P.Orientation → T) (x y : S),
      (Φ ((∏ b ∈ s, (tr (g b) - 1 : MonoidAlgebra ℤ T)) • x)).1 y = (Φ x).1 ((∏ b ∈ s, (tr (g b)⁻¹ - 1 : MonoidAlgebra ℤ T)) • y) := by
    intro s g
    induction s using Finset.induction_on with
    | empty => intro x y; simp
    | insert i s hi ih =>
      intro x y
      rw [Finset.prod_insert hi, Finset.prod_insert hi, mul_comm (tr (g i)⁻¹ - 1), mul_smul, mul_smul, ← ih, sub_smul, one_smul, sub_smul, one_smul,
        map_sub, map_sub, ← hΦ]
      rfl
  obtain ⟨u⟩ := (P.coreData hP).exists_trans
  have h2 : ∀ x : S, x ∈ P.K a := fun x => (mem_K_iff u a x).mpr (Φ.injective (by
    rw [map_zero]
    refine Subtype.ext (AddMonoidHom.ext fun y => ?_)
    exact (adj _ _ x y).trans (h1 _ (Φ x).2 _ (alpha_smul_mem u.inv a y))))
  obtain ⟨p, hp, hpa⟩ := a.2
  have hpS : p ∈ P.planonModule a := Submodule.subset_span ⟨hp, hpa⟩
  have h3 : p = 0 := (P.coreData hP).modular p fun b => by
    by_cases hb : b = a
    · rw [hb]; exact h2 p
    · exact ((P.coreData hP).mem_Sa_iff a p).mp hpS b hb
  exact not_planon_zero P.toFusionTheory (h3 ▸ hp)

/-- the main theorem without the hypothesis on `t` -/
theorem constraint_group_dual' (hP : P.PlanonModular) (t : T) (Φ : S ≃+ localDual S t)
    (hΦ : ∀ (g : T) (x y : S), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  P.constraint_group_dual hP t (transverse_of_dual P hP t Φ hΦ) Φ hΦ

end P

end R11.Sanity

#print axioms R11.Sanity.not_planon_zero
#print axioms R11.Sanity.planon_of_mem
#print axioms R11.Sanity.W₁_eq_zero
#print axioms R11.Sanity.every_triple
#print axioms R11.Sanity.exists_normal
#print axioms R11.Sanity.modular_iff
#print axioms R11.Sanity.zero_case
#print axioms R11.Sanity.finite_without_duality
#print axioms R11.Sanity.constraint_group_dual'
#print axioms R11.Sanity.localDual_stable
#print axioms R11.Sanity.trivial_of_no_planon
#print axioms R11.Sanity.transverse_of_dual
