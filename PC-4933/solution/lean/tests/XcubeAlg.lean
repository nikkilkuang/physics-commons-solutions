import PC4933.Braiding
import D_example

/-!
# The X-cube model, part 1: algebra of finitely supported functions on `ℤ³`

`D k` is the operator `x_k - 1`, `P i` sets the coordinate `i` to zero (sums over the lines in direction `i`), `pr n k` sums over the planes orthogonal to `k`.
-/

open Module PC4933

noncomputable section

namespace XC

open R11.Ex (T3 X)

variable {V : Type*} [AddCommGroup V]

/-! ### push forward -/

/-- push forward of finitely supported functions along a homomorphism -/
def push {T T' : Type*} [CommGroup T] [CommGroup T'] (c : T →* T') : Lat T V →+ Lat T' V := (Finsupp.mapDomain.addMonoidHom c : (T →₀ V) →+ (T' →₀ V))

theorem push_tr {T T' : Type*} [CommGroup T] [CommGroup T'] (c : T →* T') (g : T) (f : Lat T V) : push c (tr g • f) = tr (c g) • push c f := by
  rw [Lat.tr_smul_def, Lat.tr_smul_def]
  have h : ⇑c ∘ (g * ·) = (c g * ·) ∘ ⇑c := funext fun h => map_mul c g h
  exact (Finsupp.mapDomain_comp (v := (f : T →₀ V))).symm.trans ((congrArg (fun k => Finsupp.mapDomain k (f : T →₀ V)) h).trans Finsupp.mapDomain_comp)

theorem push_push {T T' T'' : Type*} [CommGroup T] [CommGroup T'] [CommGroup T''] (c : T →* T') (c' : T' →* T'') (f : Lat T V) :
    push c' (push c f) = push (c'.comp c) f := by
  exact (Finsupp.mapDomain_comp (f := c) (g := c') (v := (f : T →₀ V))).symm

/-- the function with value `v` at `g` -/
def sg {T : Type*} [CommGroup T] (g : T) (v : V) : Lat T V := (Finsupp.single g v : T →₀ V)

theorem push_sg {T T' : Type*} [CommGroup T] [CommGroup T'] (c : T →* T') (g : T) (v : V) : push c (sg g v) = sg (c g) v := Finsupp.mapDomain_single

theorem tr_sg {T : Type*} [CommGroup T] (g h : T) (v : V) : tr g • sg h v = sg (g * h) v := by
  rw [Lat.tr_smul_def]; exact Finsupp.mapDomain_single

theorem lat_induction {T : Type*} [CommGroup T] {p : Lat T V → Prop} (f : Lat T V) (h0 : p 0) (hadd : ∀ f g, p f → p g → p (f + g))
    (hs : ∀ g v, p (sg g v)) : p f := Finsupp.induction_linear (f : T →₀ V) h0 (fun f g => hadd f g) hs

/-! ### the operators `D k` and `P i` -/

/-- `x_k - 1` -/
def D (k : Fin 3) : MonoidAlgebra ℤ T3 := tr (X k) - 1

theorem D_smul {M : Type*} [AddCommGroup M] [Module (MonoidAlgebra ℤ T3) M] (k : Fin 3) (f : M) : D k • f = tr (X k) • f - f := by
  unfold D; rw [sub_smul, one_smul]

theorem D_comm {M : Type*} [AddCommGroup M] [Module (MonoidAlgebra ℤ T3) M] (i j : Fin 3) (f : M) : D i • D j • f = D j • D i • f := smul_comm _ _ _

/-- set the coordinate `i` to zero -/
def z0 (i : Fin 3) : T3 →* T3 := MonoidHom.mk' (fun g => Multiplicative.ofAdd (Function.update g.toAdd i 0)) (fun g h => by
  apply Multiplicative.toAdd.injective
  funext j
  change Function.update (g.toAdd + h.toAdd) i 0 j = Function.update g.toAdd i 0 j + Function.update h.toAdd i 0 j
  by_cases hj : j = i
  · subst hj; simp
  · simp [Function.update_of_ne hj])

theorem z0_apply (i j : Fin 3) (g : T3) : (z0 i g).toAdd j = if j = i then 0 else g.toAdd j := by
  change Function.update g.toAdd i 0 j = _
  rw [Function.update_apply]

theorem T3_ext {g h : T3} (H : ∀ j, g.toAdd j = h.toAdd j) : g = h := Multiplicative.toAdd.injective (funext H)

theorem X_apply (k j : Fin 3) : (X k).toAdd j = if j = k then 1 else 0 := by
  change (Pi.single k 1 : Fin 3 → ℤ) j = _
  rw [Pi.single_apply]

theorem X_zpow_apply (k j : Fin 3) (m : ℤ) : (X k ^ m).toAdd j = if j = k then m else 0 := by
  rw [toAdd_zpow, Pi.smul_apply, X_apply]; split_ifs <;> simp

theorem mul_apply (g h : T3) (j : Fin 3) : (g * h).toAdd j = g.toAdd j + h.toAdd j := rfl

theorem z0_X_same (i : Fin 3) : z0 i (X i) = 1 := T3_ext fun j => by
  rw [z0_apply, X_apply]; split_ifs <;> rfl

theorem z0_X_ne {i k : Fin 3} (h : k ≠ i) : z0 i (X k) = X k := T3_ext fun j => by
  rw [z0_apply]; split_ifs with hj
  · rw [X_apply, ite_eq_right (by rw [hj]; exact h.symm)]
  · rfl

/-- sums over the lines in direction `i` -/
def P (i : Fin 3) : Lat T3 V →+ Lat T3 V := push (z0 i)

theorem P_D_same (i : Fin 3) (f : Lat T3 V) : P i (D i • f) = 0 := by
  rw [D_smul, map_sub]; unfold P; rw [push_tr, z0_X_same, tr_one_smul, sub_self]

theorem P_D_ne {i k : Fin 3} (h : k ≠ i) (f : Lat T3 V) : P i (D k • f) = D k • P i f := by
  rw [D_smul, D_smul, map_sub]; unfold P; rw [push_tr, z0_X_ne h]

theorem P_comm (i j : Fin 3) (f : Lat T3 V) : P i (P j f) = P j (P i f) := by
  have h : (z0 i).comp (z0 j) = (z0 j).comp (z0 i) := by
    refine MonoidHom.ext fun g => T3_ext fun k => ?_
    rw [MonoidHom.comp_apply, MonoidHom.comp_apply, z0_apply, z0_apply, z0_apply, z0_apply]
    split_ifs <;> rfl
  unfold P; rw [push_push, push_push, h]

theorem D_inj (k : Fin 3) {f : Lat T3 V} (h : D k • f = 0) : f = 0 := by
  have h1 : tr (X k) • f = f := by rw [D_smul] at h; exact sub_eq_zero.mp h
  have h2 : ∀ m : ℕ, tr (X k ^ m) • f = f := by
    intro m
    induction m with
    | zero => rw [pow_zero, tr_one_smul]
    | succ m ih => rw [pow_succ, tr_mul_smul, h1, ih]
  refine Lat.ext fun g => ?_
  by_contra hne
  refine Set.infinite_of_injective_forall_mem (s := {h : T3 | f h ≠ 0}) (f := fun m : ℕ => (X k ^ m)⁻¹ * g) (fun (a b : ℕ) (hab : (X k ^ a)⁻¹ * g = (X k ^ b)⁻¹ * g) => ?_)
    (fun m => ?_) f.finite_support
  · have h3 : X k ^ a = X k ^ b := inv_injective (mul_right_cancel hab)
    have h4 := congrArg (fun u : T3 => u.toAdd k) h3
    simp only [R11.Ex.X_pow, Pi.single_eq_same, mul_one] at h4
    exact_mod_cast h4
  · change f ((X k ^ m)⁻¹ * g) ≠ 0
    rw [← Lat.tr_smul_apply, h2]; exact hne

theorem exists_sub_P (i : Fin 3) (f : Lat T3 V) : ∃ a, f - P i f = D i • a := by
  suffices h : f - P i f ∈ LinearMap.range (LinearMap.lsmul (MonoidAlgebra ℤ T3) (Lat T3 V) (D i)) by
    obtain ⟨a, ha⟩ := h; exact ⟨a, ha.symm⟩
  set N := LinearMap.range (LinearMap.lsmul (MonoidAlgebra ℤ T3) (Lat T3 V) (D i)) with hN
  induction f using lat_induction with
  | h0 => rw [map_zero, sub_zero]; exact N.zero_mem
  | hadd f g hf hg => rw [map_add, add_sub_add_comm]; exact N.add_mem hf hg
  | hs g v =>
    have h1 : X i ∈ (stab (N.mkQ (sg (z0 i g) v)) : Subgroup T3) := by
      rw [mem_stab, ← map_smul, ← sub_eq_zero, ← map_sub, ← D_smul]
      exact (Submodule.Quotient.mk_eq_zero N).mpr ⟨_, rfl⟩
    have h2 := Subgroup.zpow_mem _ h1 (g.toAdd i)
    rw [mem_stab, ← map_smul, ← sub_eq_zero, ← map_sub, tr_sg] at h2
    have h3 : X i ^ (g.toAdd i) * z0 i g = g := T3_ext fun j => by
      rw [mul_apply, X_zpow_apply, z0_apply]; split_ifs with h
      · rw [h, add_zero]
      · rw [zero_add]
    rw [h3] at h2
    have h4 := (Submodule.Quotient.mk_eq_zero N).mp h2
    unfold P; rw [push_sg]; exact h4

theorem exists_D (i : Fin 3) {f : Lat T3 V} (h : P i f = 0) : ∃ a, f = D i • a := by
  obtain ⟨a, ha⟩ := exists_sub_P i f
  exact ⟨a, by rw [← ha, h, sub_zero]⟩

/-! ### exactness -/

/-- a function whose sums over all coordinate planes vanish -/
theorem exists_of_planes {E : Lat T3 V} (h01 : P 0 (P 1 E) = 0) (h12 : P 1 (P 2 E) = 0) (h02 : P 0 (P 2 E) = 0) :
    ∃ q₀ q₁ q₂ : Lat T3 V, E = D 1 • D 2 • q₀ + D 2 • D 0 • q₁ + D 0 • D 1 • q₂ := by
  obtain ⟨b, hb⟩ := exists_sub_P 2 E
  obtain ⟨a, ha⟩ := exists_D 0 h02
  have h1 : P 1 a = 0 := D_inj 0 (by rw [← P_D_ne (by decide), ← ha, h12])
  obtain ⟨c, rfl⟩ := exists_D 1 h1
  have h2 : P 0 (P 1 b) = 0 := by
    apply D_inj 2
    rw [← P_D_ne (by decide), ← P_D_ne (by decide), ← hb, map_sub, map_sub, h01, ha, P_comm 0 1, P_D_same, map_zero, sub_zero]
  obtain ⟨e, he⟩ := exists_sub_P 1 b
  obtain ⟨f, hf⟩ := exists_D 0 h2
  refine ⟨e, f, c, ?_⟩
  have h3 : b = D 0 • f + D 1 • e := by rw [← he, ← hf]; abel
  have h4 : E = P 2 E + D 2 • b := by rw [← hb]; abel
  rw [h4, ha, h3, smul_add, D_comm 1 2]; abel

/-- `M₀ + M₁ + M₂ = 0`, and the sums of `M_k` over the planes orthogonal to `k` vanish -/
theorem exists_of_planes' {M₀ M₁ M₂ : Lat T3 V} (h : M₀ + M₁ + M₂ = 0) (h0 : P 1 (P 2 M₀) = 0) (h1 : P 0 (P 2 M₁) = 0) (h2 : P 0 (P 1 M₂) = 0) :
    ∃ p₀ p₁ p₂ : Lat T3 V, M₀ = D 2 • p₂ - D 1 • p₁ ∧ M₁ = D 0 • p₀ - D 2 • p₂ ∧ M₂ = D 1 • p₁ - D 0 • p₀ := by
  obtain ⟨a, ha⟩ := exists_sub_P 2 M₀
  obtain ⟨b, hb⟩ := exists_D 1 h0
  -- `M₀ = D₂ a + D₁ b`
  have e0 : M₀ = D 2 • a + D 1 • b := by rw [← ha, ← hb]; abel
  let G := M₁ + D 2 • a
  have hG2 : P 2 (P 0 G) = 0 := by
    change P 2 (P 0 (M₁ + D 2 • a)) = 0
    rw [map_add, map_add, P_comm 2 0, h1, P_comm 2 0, P_D_same, map_zero, zero_add]
  have hG1 : P 1 (P 0 G) = 0 := by
    have h3 : G = - (M₂ + D 1 • b) := by
      change M₁ + D 2 • a = _
      have : M₁ = - (M₀ + M₂) := by rw [eq_neg_iff_add_eq_zero, ← h]; abel
      rw [this, e0]; abel
    rw [h3, map_neg, map_neg, map_add, map_add, P_comm 1 0, h2, P_comm 1 0, P_D_same, map_zero, zero_add, neg_zero]
  obtain ⟨e, he⟩ := exists_sub_P 0 G
  obtain ⟨f, hf⟩ := exists_D 2 hG2
  have h4 : P 1 f = 0 := D_inj 2 (by rw [← P_D_ne (by decide), ← hf, hG1])
  obtain ⟨f, rfl⟩ := exists_D 1 h4
  have e1 : M₁ = D 0 • e + D 2 • D 1 • f - D 2 • a := by
    have : G = D 0 • e + D 2 • D 1 • f := by rw [← he, ← hf]; abel
    rw [← this]; change _ = M₁ + D 2 • a - D 2 • a; abel
  refine ⟨e, - b - D 2 • f, a - D 1 • f, ?_, ?_, ?_⟩
  · rw [e0, smul_sub, smul_sub, smul_neg, D_comm 1 2]; abel
  · rw [e1, smul_sub]; abel
  · have : M₂ = - (M₀ + M₁) := by rw [eq_neg_iff_add_eq_zero, ← h]; abel
    rw [this, e0, e1, smul_sub, smul_neg, D_comm 1 2]; abel

/-- operators that commute with all vertex terms -/
theorem exists_cube {p₀ p₁ p₂ : Lat T3 V} (h1 : D 0 • p₀ = D 1 • p₁) (h2 : D 0 • p₀ = D 2 • p₂) :
    ∃ s, p₀ = D 1 • D 2 • s ∧ p₁ = D 2 • D 0 • s ∧ p₂ = D 0 • D 1 • s := by
  have h3 : P 1 p₀ = 0 := D_inj 0 (by rw [← P_D_ne (by decide), h1, P_D_same])
  obtain ⟨a, rfl⟩ := exists_D 1 h3
  have h4 : P 2 a = 0 := D_inj 0 (D_inj 1 (by rw [← P_D_ne (by decide), ← P_D_ne (by decide), ← D_comm 0 1, h2, P_D_same]))
  obtain ⟨s, rfl⟩ := exists_D 2 h4
  refine ⟨s, rfl, ?_, ?_⟩
  · rw [← sub_eq_zero]; apply D_inj 1; rw [smul_sub, ← h1, D_comm 1 2 (D 0 • s), D_comm 1 0 s, D_comm 2 0, D_comm 2 1, sub_self]
  · rw [← sub_eq_zero]; apply D_inj 2; rw [smul_sub, ← h2, D_comm 2 0, D_comm 2 1, sub_self]

/-- operators that commute with all cube terms -/
theorem exists_vertex {q₀ q₁ q₂ : Lat T3 V} (h : D 1 • D 2 • q₀ + D 2 • D 0 • q₁ + D 0 • D 1 • q₂ = 0) :
    ∃ r₀ r₁ r₂, r₀ + r₁ + r₂ = 0 ∧ q₀ = D 0 • r₀ ∧ q₁ = D 1 • r₁ ∧ q₂ = D 2 • r₂ := by
  have h0 : P 0 q₀ = 0 := by
    apply D_inj 2; apply D_inj 1
    have := congrArg (P 0) h
    rw [map_add, map_add, P_D_ne (by decide), P_D_ne (by decide), D_comm 2 0, P_D_same, P_D_same, add_zero, add_zero, map_zero] at this
    exact this
  have h1 : P 1 q₁ = 0 := by
    apply D_inj 0; apply D_inj 2
    have := congrArg (P 1) h
    rw [map_add, map_add, P_D_same, D_comm 0 1, P_D_same, P_D_ne (by decide), P_D_ne (by decide), add_zero, zero_add, map_zero] at this
    exact this
  have h2 : P 2 q₂ = 0 := by
    apply D_inj 1; apply D_inj 0
    have := congrArg (P 2) h
    rw [map_add, map_add, P_D_same, D_comm 1 2, P_D_same, P_D_ne (by decide), P_D_ne (by decide), zero_add, zero_add, map_zero] at this
    exact this
  obtain ⟨r₀, rfl⟩ := exists_D 0 h0
  obtain ⟨r₁, rfl⟩ := exists_D 1 h1
  obtain ⟨r₂, rfl⟩ := exists_D 2 h2
  refine ⟨r₀, r₁, r₂, ?_, rfl, rfl, rfl⟩
  apply D_inj 0; apply D_inj 1; apply D_inj 2
  have e1 : D 2 • D 0 • D 1 • r₁ = D 2 • D 1 • D 0 • r₁ := by rw [D_comm 0 1]
  have e2 : D 0 • D 1 • D 2 • r₂ = D 2 • D 1 • D 0 • r₂ := by rw [D_comm 1 2, D_comm 0 2, D_comm 0 1]
  rw [← h, D_comm 1 2 (D 0 • r₀), e1, e2]
  simp only [smul_add]

end XC
