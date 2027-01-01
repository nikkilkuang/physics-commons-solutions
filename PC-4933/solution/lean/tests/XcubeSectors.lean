import XcubeCode

/-!
# The X-cube model, part 4: the sectors of the X-cube code form the fusion module of [W, Sec. V]
-/

open Module PC4933

noncomputable section

set_option linter.unusedSectionVars false

namespace XC

open R11.Ex (T3 X L sh aug SV VX ιX JX)

variable (n : ℕ) [NeZero n]

/-! ### functionals with values in `ℤ_n` -/

section lift

variable {N : Type} [AddCommGroup N] [Module (MonoidAlgebra ℤ T3) N]

/-- the values of a functional on the translates of `m`, as a linear function of the functional -/
def gfl (m : N) : LocDual T3 N →ₗ[MonoidAlgebra ℤ T3] Lat T3 QZ where
  toFun ζ := gf ζ m
  map_add' _ _ := Lat.ext fun _ => rfl
  map_smul' r ζ := by
    have h : toD (r • ζ) m = (r • toD ζ) m := by rw [map_smul]
    exact h

theorem gfl_apply (m : N) (ζ : LocDual T3 N) : gfl m ζ = gf ζ m := rfl

theorem exists_lift_lf (f : N →ₗ[MonoidAlgebra ℤ T3] Lat T3 QZ) (h : ∀ x, n • f x = 0) : ∃ f' : N →ₗ[MonoidAlgebra ℤ T3] Lat T3 (ZMod n), ∀ x, lf n (f' x) = f x := by
  have hmem : ∀ x, f x ∈ LinearMap.range (lf n) := fun x => by
    have hx : ∀ g, ∃ a, frac n a = f x g := fun g => exists_frac n _ (DFunLike.congr_fun (h x) g)
    choose a ha using hx
    refine ⟨(Finsupp.ofSupportFinite a ((f x).finite_support.subset fun g hg h0 => hg ?_) : T3 →₀ ZMod n), Lat.ext fun g => ha g⟩
    exact frac_injective n (by rw [ha, map_zero]; exact h0)
  let e := LinearEquiv.ofInjective (lf n) (lf_injective n)
  refine ⟨e.symm.toLinearMap ∘ₗ f.codRestrict _ hmem, fun x => ?_⟩
  exact congrArg Subtype.val (e.apply_symm_apply ⟨f x, hmem x⟩)

/-- `(u, v) ↦ u v / n` -/
def mulF : ZMod n →+ ZMod n →+ QZ := AddMonoidHom.mk' (fun u => (frac n).comp (AddMonoidHom.mulLeft u)) (fun u v => AddMonoidHom.ext fun w => by
  change frac n ((u + v) * w) = frac n (u * w) + frac n (v * w)
  rw [add_mul, map_add])

/-- the functional `x ↦ (1/n) Σ_h x(h) a(h)` on `Lat T3 (ZMod n)` -/
def pairF (a : Lat T3 (ZMod n)) : LocDual T3 (Lat T3 (ZMod n)) :=
  ⟨toDual (AddMonoidHom.mk' (fun x => PC4933.comm (mulF n) x a) (fun _ _ => comm_add_left _ _ _ _)), fun x => comm_local (mulF n) x a⟩

theorem gf_pairF (a : Lat T3 (ZMod n)) : gf (pairF n a) (δ n) = lf n a := Lat.ext fun h => by
  rw [gf_apply, lf_apply]
  have h1 : tr h • δ n = sg h 1 := by change tr h • sg 1 1 = _; rw [tr_sg, mul_one]
  rw [h1]
  refine (comm_sg (mulF n) h 1 a).trans ?_
  change frac n (1 * a h) = _
  rw [one_mul]

/-- pull back of a local functional -/
def pull {N' : Type} [AddCommGroup N'] [Module (MonoidAlgebra ℤ T3) N'] (f : N →ₗ[MonoidAlgebra ℤ T3] N') (ζ : LocDual T3 N') : LocDual T3 N :=
  ⟨toDual ((show N' →+ QZ from (ζ : Dual N')).comp f.toAddMonoidHom), fun y => (ζ.2 (f y)).subset fun g hg => by
    change (ζ : Dual N') (f (tr g • y)) ≠ 0 at hg
    rw [map_smul] at hg; exact hg⟩

theorem gf_pull {N' : Type} [AddCommGroup N'] [Module (MonoidAlgebra ℤ T3) N'] (f : N →ₗ[MonoidAlgebra ℤ T3] N') (ζ : LocDual T3 N') (m : N) :
    gf (pull f ζ) m = gf ζ (f m) := Lat.ext fun g => by
  rw [gf_apply, gf_apply, ← map_smul]; rfl

end lift

/-! ### the syndromes of an excitation -/

/-- the stabilizer group -/
abbrev St : Submodule (MonoidAlgebra ℤ T3) (Lat T3 (Cell n)) := (code n).L

def cubeL : St n := ⟨cube n, Submodule.subset_span (by simp)⟩
def vertexL (k : Fin 3) : St n := ⟨vertex n k, Submodule.subset_span (by fin_cases k <;> simp)⟩

theorem n_smul_gf (ζ : LocDual T3 (St n)) (m : St n) : n • gf ζ m = 0 := Lat.ext fun g => by
  change n • (gf ζ m g) = 0
  rw [gf_apply, ← map_nsmul]
  have h : n • (tr g • m) = 0 := Subtype.ext (Lat.ext fun h => funext fun j => by
    change n • ((tr g • m : St n) : Lat T3 (Cell n)) h j = 0
    rw [nsmul_eq_mul, ZMod.natCast_self, zero_mul])
  rw [h, map_zero]

/-- the violations of the cube terms -/
def syE : LocDual T3 (St n) →ₗ[MonoidAlgebra ℤ T3] Lat T3 (ZMod n) := (exists_lift_lf n (gfl (cubeL n)) fun ζ => n_smul_gf n ζ _).choose
/-- the violations of the vertex terms -/
def syM (k : Fin 3) : LocDual T3 (St n) →ₗ[MonoidAlgebra ℤ T3] Lat T3 (ZMod n) := (exists_lift_lf n (gfl (vertexL n k)) fun ζ => n_smul_gf n ζ _).choose

theorem lf_syE (ζ : LocDual T3 (St n)) : lf n (syE n ζ) = gf ζ (cubeL n) := (exists_lift_lf n (gfl (cubeL n)) fun ζ => n_smul_gf n ζ _).choose_spec ζ
theorem lf_syM (k : Fin 3) (ζ : LocDual T3 (St n)) : lf n (syM n k ζ) = gf ζ (vertexL n k) := (exists_lift_lf n (gfl (vertexL n k)) fun ζ => n_smul_gf n ζ _).choose_spec ζ

theorem syM_sum (ζ : LocDual T3 (St n)) : syM n 0 ζ + syM n 1 ζ + syM n 2 ζ = 0 := by
  apply lf_injective n
  rw [map_add, map_add, lf_syM, lf_syM, lf_syM, map_zero, ← gf_add, ← gf_add]
  have h : vertexL n 0 + vertexL n 1 + vertexL n 2 = 0 := Subtype.ext (by
    change (leg n 1 - leg n 2) + (leg n 2 - leg n 0) + (leg n 0 - leg n 1) = 0
    abel)
  rw [h]; exact Lat.ext fun g => by rw [gf_apply, smul_zero, map_zero]; rfl

/-- an excitation is determined by its syndromes -/
theorem ext_syndromes {ζ ζ' : LocDual T3 (St n)} (hE : syE n ζ = syE n ζ') (hM : ∀ k, syM n k ζ = syM n k ζ') : ζ = ζ' := by
  rw [← sub_eq_zero]
  refine Subtype.ext (Dual.ext fun l => ?_)
  refine apply_of_gf (gf_eq_zero_of_span (ζ - ζ') (s := {cubeL n, vertexL n 0, vertexL n 1, vertexL n 2}) (fun m hm => ?_) ?_)
  · have h1 : ∀ m, gf (ζ - ζ') m = gf ζ m - gf ζ' m := fun m => (gfl m).map_sub ζ ζ'
    rcases hm with rfl | rfl | rfl | rfl
    · rw [h1, ← lf_syE, ← lf_syE, hE, sub_self]
    · rw [h1, ← lf_syM, ← lf_syM, hM, sub_self]
    · rw [h1, ← lf_syM, ← lf_syM, hM, sub_self]
    · rw [h1, ← lf_syM, ← lf_syM, hM, sub_self]
  · have h2 := l.2
    have h3 : Submodule.map (St n).subtype (Submodule.span (MonoidAlgebra ℤ T3) {cubeL n, vertexL n 0, vertexL n 1, vertexL n 2}) = stabilizers n := by
      rw [Submodule.map_span]; congr 1
      simp only [Set.image_insert_eq, Set.image_singleton]; rfl
    change (l : Lat T3 (Cell n)) ∈ stabilizers n at h2
    rw [← h3] at h2
    obtain ⟨m, hm, e⟩ := h2
    rw [← show m = l from Subtype.ext e]; exact hm

theorem syE_creat (q : Lat T3 (Cell n)) : syE n ((code n).creat q) = Ecr n q := lf_injective n (by
  rw [lf_syE, ← gf_cube]; exact Lat.ext fun g => rfl)
theorem syM_creat (k : Fin 3) (q : Lat T3 (Cell n)) : syM n k ((code n).creat q) = Mcr n k q := lf_injective n (by
  rw [lf_syM, ← gf_vertex]; exact Lat.ext fun g => rfl)

/-! ### all syndromes with `M 0 + M 1 + M 2 = 0` occur -/

theorem gen_add (s r₁ r₂ s' r₁' r₂' : Lat T3 (ZMod n)) : gen n (s + s') (r₁ + r₁') (r₂ + r₂') = gen n s r₁ r₂ + gen n s' r₁' r₂' := by
  refine op_ext n fun μ => ⟨?_, ?_⟩
  · rw [map_add]; unfold gen; rw [cmp_op_X, cmp_op_X, cmp_op_X]
    fin_cases μ
    · change D 1 • D 2 • (s + s') = D 1 • D 2 • s + D 1 • D 2 • s'; rw [smul_add, smul_add]
    · change D 2 • D 0 • (s + s') = D 2 • D 0 • s + D 2 • D 0 • s'; rw [smul_add, smul_add]
    · change D 0 • D 1 • (s + s') = D 0 • D 1 • s + D 0 • D 1 • s'; rw [smul_add, smul_add]
  · rw [map_add]; unfold gen; rw [cmp_op_Z, cmp_op_Z, cmp_op_Z]
    fin_cases μ
    · change tr (X 0)⁻¹ • D 0 • (-((r₁ + r₁') + (r₂ + r₂'))) = tr (X 0)⁻¹ • D 0 • (-(r₁ + r₂)) + tr (X 0)⁻¹ • D 0 • (-(r₁' + r₂'))
      rw [← smul_add, ← smul_add]; congr 2; abel
    · change tr (X 1)⁻¹ • D 1 • (r₁ + r₁') = tr (X 1)⁻¹ • D 1 • r₁ + tr (X 1)⁻¹ • D 1 • r₁'; rw [smul_add, smul_add]
    · change tr (X 2)⁻¹ • D 2 • (r₂ + r₂') = tr (X 2)⁻¹ • D 2 • r₂ + tr (X 2)⁻¹ • D 2 • r₂'; rw [smul_add, smul_add]

theorem gen_tr (g : T3) (s r₁ r₂ : Lat T3 (ZMod n)) : gen n (tr g • s) (tr g • r₁) (tr g • r₂) = tr g • gen n s r₁ r₂ := by
  refine op_ext n fun μ => ⟨?_, ?_⟩
  · rw [map_smul]; unfold gen; rw [cmp_op_X, cmp_op_X]
    fin_cases μ
    · change D 1 • D 2 • tr g • s = tr g • D 1 • D 2 • s; simp only [tr_smul_comm g]
    · change D 2 • D 0 • tr g • s = tr g • D 2 • D 0 • s; simp only [tr_smul_comm g]
    · change D 0 • D 1 • tr g • s = tr g • D 0 • D 1 • s; simp only [tr_smul_comm g]
  · rw [map_smul]; unfold gen; rw [cmp_op_Z, cmp_op_Z]
    fin_cases μ
    · change tr (X 0)⁻¹ • D 0 • (-(tr g • r₁ + tr g • r₂)) = tr g • tr (X 0)⁻¹ • D 0 • (-(r₁ + r₂))
      rw [← smul_add, ← smul_neg, tr_smul_comm g, tr_smul_comm g]
    · change tr (X 1)⁻¹ • D 1 • tr g • r₁ = tr g • tr (X 1)⁻¹ • D 1 • r₁; rw [tr_smul_comm g, tr_smul_comm g]
    · change tr (X 2)⁻¹ • D 2 • tr g • r₂ = tr g • tr (X 2)⁻¹ • D 2 • r₂; rw [tr_smul_comm g, tr_smul_comm g]

/-- the parametrization of the stabilizer group by patterns -/
def genL : (Lat T3 (ZMod n) × Lat T3 (ZMod n) × Lat T3 (ZMod n)) →ₗ[MonoidAlgebra ℤ T3] St n :=
  linOfTr (AddMonoidHom.mk' (fun x => ⟨gen n x.1 x.2.1 x.2.2, gen_mem n _ _ _⟩) (fun _ _ => Subtype.ext (gen_add n _ _ _ _ _ _)))
    (fun g _ => Subtype.ext (gen_tr n g _ _ _))

theorem genL_bijective : Function.Bijective (genL n) := by
  constructor
  · refine (injective_iff_map_eq_zero _).mpr fun ⟨s, r₁, r₂⟩ h => ?_
    have h0 : gen n s r₁ r₂ = 0 := congrArg Subtype.val h
    have hinv : ∀ (g : T3) (f : Lat T3 (ZMod n)), tr g⁻¹ • f = 0 → f = 0 := fun g f hf => by
      rw [← tr_one_smul (T := T3) f, ← mul_inv_cancel g, tr_mul_smul, hf, smul_zero]
    have e0 : D 1 • D 2 • s = 0 := by
      have := congrArg (cmp n (0, 0)) h0; unfold gen at this; rw [cmp_op_X, map_zero] at this; exact this
    have e1 : tr (X 1)⁻¹ • D 1 • r₁ = 0 := by
      have := congrArg (cmp n (1, 1)) h0; unfold gen at this; rw [cmp_op_Z, map_zero] at this; exact this
    have e2 : tr (X 2)⁻¹ • D 2 • r₂ = 0 := by
      have := congrArg (cmp n (2, 1)) h0; unfold gen at this; rw [cmp_op_Z, map_zero] at this; exact this
    rw [D_inj 2 (D_inj 1 e0), D_inj 1 (hinv _ _ e1), D_inj 2 (hinv _ _ e2)]; rfl
  · intro ⟨q, hq⟩
    obtain ⟨hE, hM⟩ := syndromes_of_mem n hq
    obtain ⟨s, r₁, r₂, rfl⟩ := exists_gen n hE hM
    exact ⟨(s, r₁, r₂), rfl⟩

theorem genL_cube : genL n (δ n, 0, 0) = cubeL n := Subtype.ext (op_ext n fun μ => by
  change cmp n (μ, 0) (gen n (δ n) 0 0) = cmp n (μ, 0) (cube n) ∧ cmp n (μ, 1) (gen n (δ n) 0 0) = cmp n (μ, 1) (cube n)
  unfold gen; rw [cmp_op_X, cmp_op_Z, cmp_cube_X, cmp_cube_Z]
  refine ⟨rfl, ?_⟩
  fin_cases μ
  · change tr (X 0)⁻¹ • D 0 • (-(0 + 0)) = _; rw [add_zero, neg_zero, smul_zero, smul_zero]
  · change tr (X 1)⁻¹ • D 1 • 0 = _; rw [smul_zero, smul_zero]
  · change tr (X 2)⁻¹ • D 2 • 0 = _; rw [smul_zero, smul_zero])

theorem genL_vertex1 : genL n (0, 0, δ n) = vertexL n 1 := Subtype.ext (op_ext n fun μ => by
  change cmp n (μ, 0) (gen n 0 0 (δ n)) = cmp n (μ, 0) (leg n 2 - leg n 0) ∧ cmp n (μ, 1) (gen n 0 0 (δ n)) = cmp n (μ, 1) (leg n 2 - leg n 0)
  unfold gen; rw [cmp_op_X, cmp_op_Z, map_sub, map_sub, cmp_leg_X, cmp_leg_X, sub_zero]
  fin_cases μ
  · refine ⟨by change D 1 • D 2 • (0 : Lat T3 (ZMod n)) = 0; rw [smul_zero, smul_zero], ?_⟩
    change tr (X 0)⁻¹ • D 0 • (-(0 + δ n)) = cmp n (0, 1) (leg n 2) - cmp n (0, 1) (leg n 0)
    rw [cmp_leg_same, cmp_leg_ne n (by decide), zero_add, zero_sub, smul_neg, smul_neg]
  · refine ⟨by change D 2 • D 0 • (0 : Lat T3 (ZMod n)) = 0; rw [smul_zero, smul_zero], ?_⟩
    change tr (X 1)⁻¹ • D 1 • 0 = cmp n (1, 1) (leg n 2) - cmp n (1, 1) (leg n 0)
    rw [cmp_leg_ne n (by decide), cmp_leg_ne n (by decide), smul_zero, smul_zero, sub_zero]
  · refine ⟨by change D 0 • D 1 • (0 : Lat T3 (ZMod n)) = 0; rw [smul_zero, smul_zero], ?_⟩
    change tr (X 2)⁻¹ • D 2 • δ n = cmp n (2, 1) (leg n 2) - cmp n (2, 1) (leg n 0)
    rw [cmp_leg_same, cmp_leg_ne n (by decide), sub_zero])

theorem genL_vertex2 : genL n (0, -δ n, 0) = vertexL n 2 := Subtype.ext (op_ext n fun μ => by
  change cmp n (μ, 0) (gen n 0 (-δ n) 0) = cmp n (μ, 0) (leg n 0 - leg n 1) ∧ cmp n (μ, 1) (gen n 0 (-δ n) 0) = cmp n (μ, 1) (leg n 0 - leg n 1)
  unfold gen; rw [cmp_op_X, cmp_op_Z, map_sub, map_sub, cmp_leg_X, cmp_leg_X, sub_zero]
  fin_cases μ
  · refine ⟨by change D 1 • D 2 • (0 : Lat T3 (ZMod n)) = 0; rw [smul_zero, smul_zero], ?_⟩
    change tr (X 0)⁻¹ • D 0 • (-(-δ n + 0)) = cmp n (0, 1) (leg n 0) - cmp n (0, 1) (leg n 1)
    rw [cmp_leg_same, cmp_leg_ne n (by decide), add_zero, neg_neg, sub_zero]
  · refine ⟨by change D 2 • D 0 • (0 : Lat T3 (ZMod n)) = 0; rw [smul_zero, smul_zero], ?_⟩
    change tr (X 1)⁻¹ • D 1 • (-δ n) = cmp n (1, 1) (leg n 0) - cmp n (1, 1) (leg n 1)
    rw [cmp_leg_same, cmp_leg_ne n (by decide), zero_sub, smul_neg, smul_neg]
  · refine ⟨by change D 0 • D 1 • (0 : Lat T3 (ZMod n)) = 0; rw [smul_zero, smul_zero], ?_⟩
    change tr (X 2)⁻¹ • D 2 • 0 = cmp n (2, 1) (leg n 0) - cmp n (2, 1) (leg n 1)
    rw [cmp_leg_ne n (by decide), cmp_leg_ne n (by decide), smul_zero, smul_zero, sub_zero])

theorem exists_excitation (e m₀ m₁ m₂ : Lat T3 (ZMod n)) (h : m₀ + m₁ + m₂ = 0) :
    ∃ ζ : LocDual T3 (St n), syE n ζ = e ∧ syM n 0 ζ = m₀ ∧ syM n 1 ζ = m₁ ∧ syM n 2 ζ = m₂ := by
  let Λ := LinearEquiv.ofBijective (genL n) (genL_bijective n)
  let p₁ : St n →ₗ[MonoidAlgebra ℤ T3] Lat T3 (ZMod n) := LinearMap.fst (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n) × Lat T3 (ZMod n)) ∘ₗ Λ.symm.toLinearMap
  let p₂ : St n →ₗ[MonoidAlgebra ℤ T3] Lat T3 (ZMod n) := LinearMap.fst (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n)) ∘ₗ LinearMap.snd (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n) × Lat T3 (ZMod n)) ∘ₗ Λ.symm.toLinearMap
  let p₃ : St n →ₗ[MonoidAlgebra ℤ T3] Lat T3 (ZMod n) := LinearMap.snd (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n)) ∘ₗ LinearMap.snd (MonoidAlgebra ℤ T3) (Lat T3 (ZMod n)) (Lat T3 (ZMod n) × Lat T3 (ZMod n)) ∘ₗ Λ.symm.toLinearMap
  have hΛ : ∀ x, Λ.symm (genL n x) = x := fun x => Λ.symm_apply_apply x
  let ζ : LocDual T3 (St n) := pull p₁ (pairF n e) - pull p₂ (pairF n m₂) + pull p₃ (pairF n m₁)
  have hζ : ∀ x : Lat T3 (ZMod n) × Lat T3 (ZMod n) × Lat T3 (ZMod n), gf ζ (genL n x) = gf (pairF n e) x.1 - gf (pairF n m₂) x.2.1 + gf (pairF n m₁) x.2.2 := by
    intro x
    have h1 : gf ζ (genL n x) = gf (pull p₁ (pairF n e)) (genL n x) - gf (pull p₂ (pairF n m₂)) (genL n x) + gf (pull p₃ (pairF n m₁)) (genL n x) := by
      change gfl _ ζ = gfl _ _ - gfl _ _ + gfl _ _
      rw [← map_sub, ← map_add]
    rw [h1, gf_pull, gf_pull, gf_pull]
    change gf _ (Λ.symm (genL n x)).1 - gf _ (Λ.symm (genL n x)).2.1 + gf _ (Λ.symm (genL n x)).2.2 = _
    rw [hΛ]
  have h0 : ∀ ξ : LocDual T3 (Lat T3 (ZMod n)), gf ξ 0 = 0 := fun ξ => Lat.ext fun g => by rw [gf_apply, smul_zero, map_zero]; rfl
  have e1 : syM n 1 ζ = m₁ := lf_injective n (by rw [lf_syM, ← genL_vertex1, hζ, h0, h0, gf_pairF, sub_zero, zero_add])
  have e2 : syM n 2 ζ = m₂ := lf_injective n (by
    rw [lf_syM, ← genL_vertex2, hζ, h0, h0, ← neg_one_smul (MonoidAlgebra ℤ T3) (δ n), gf_smul, map_neg, map_one, gf_pairF, neg_one_smul, sub_neg_eq_add, zero_add, add_zero])
  refine ⟨ζ, lf_injective n (by rw [lf_syE, ← genL_cube, hζ, h0, h0, gf_pairF, sub_zero, add_zero]), ?_, e1, e2⟩
  have h3 := syM_sum n ζ
  rw [e1, e2] at h3
  have h4 : syM n 0 ζ = -(m₁ + m₂) := by rw [eq_neg_iff_add_eq_zero, ← h3]; abel
  rw [h4, eq_comm, eq_neg_iff_add_eq_zero, ← h]; abel

/-! ### the isomorphism of the sectors with the fusion module -/

/-- the class of an excitation -/
def Ψ₀ : LocDual T3 (St n) →ₗ[MonoidAlgebra ℤ T3] SV n ιX (VX n) := Θ (syE n) (syM n) (syM_sum n)

theorem Ψ₀_eq_zero (ζ : LocDual T3 (St n)) : Ψ₀ n ζ = 0 ↔ ζ ∈ LinearMap.range (code n).creat := by
  unfold Ψ₀; rw [Θ_eq_zero]
  constructor
  · rintro ⟨⟨q₀, q₁, q₂, hE⟩, p₀, p₁, p₂, h0, h1, h2⟩
    refine ⟨op n ![-p₀, -p₁, -p₂] ![tr (X 2) • tr (X 1) • q₀, tr (X 0) • tr (X 2) • q₁, tr (X 1) • tr (X 0) • q₂], ext_syndromes n ?_ fun k => ?_⟩
    · have hinv : ∀ (g : T3) (f : Lat T3 (ZMod n)), tr g⁻¹ • tr g • f = f := fun g f => by rw [← tr_mul_smul, inv_mul_cancel, tr_one_smul]
      rw [syE_creat, Ecr_apply, cmp_op_Z, cmp_op_Z, cmp_op_Z, hE]
      change D 1 • D 2 • tr (X 1)⁻¹ • tr (X 2)⁻¹ • tr (X 2) • tr (X 1) • q₀ + D 2 • D 0 • tr (X 2)⁻¹ • tr (X 0)⁻¹ • tr (X 0) • tr (X 2) • q₁ +
        D 0 • D 1 • tr (X 0)⁻¹ • tr (X 1)⁻¹ • tr (X 1) • tr (X 0) • q₂ = _
      rw [hinv, hinv, hinv, hinv, hinv, hinv]
    · rw [syM_creat, Mcr_apply, cmp_op_X, cmp_op_X]
      fin_cases k
      · change D 1 • (-p₁) - D 2 • (-p₂) = syM n 0 ζ
        rw [h0, smul_neg, smul_neg]; abel
      · change D 2 • (-p₂) - D 0 • (-p₀) = syM n 1 ζ
        rw [h1, smul_neg, smul_neg]; abel
      · change D 0 • (-p₀) - D 1 • (-p₁) = syM n 2 ζ
        rw [h2, smul_neg, smul_neg]; abel
  · rintro ⟨q, rfl⟩
    refine ⟨⟨_, _, _, by rw [syE_creat, Ecr_apply]⟩, -cmp n (0, 0) q, -cmp n (1, 0) q, -cmp n (2, 0) q, ?_, ?_, ?_⟩
    · rw [syM_creat, Mcr_apply, smul_neg, smul_neg]
      change D 1 • cmp n (1, 0) q - D 2 • cmp n (2, 0) q = _; abel
    · rw [syM_creat, Mcr_apply, smul_neg, smul_neg]
      change D 2 • cmp n (2, 0) q - D 0 • cmp n (0, 0) q = _; abel
    · rw [syM_creat, Mcr_apply, smul_neg, smul_neg]
      change D 0 • cmp n (0, 0) q - D 1 • cmp n (1, 0) q = _; abel

theorem Ψ₀_surjective : Function.Surjective (Ψ₀ n) := Θ_surjective _ _ _ (exists_excitation n)

/-- **The module of point-like sectors of the X-cube code is the fusion module of [W, Sec. V].** -/
def Ψ : (code n).Sectors ≃ₗ[MonoidAlgebra ℤ T3] SV n ιX (VX n) :=
  (Submodule.quotEquivOfEq _ _ (by ext ζ; rw [LinearMap.mem_ker, Ψ₀_eq_zero])).trans ((Ψ₀ n).quotKerEquivOfSurjective (Ψ₀_surjective n))

theorem Ψ_sector (ζ : LocDual T3 (St n)) : Ψ n ((code n).sector ζ) = Ψ₀ n ζ := rfl

end XC
