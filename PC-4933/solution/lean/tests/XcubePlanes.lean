import XcubeAlg

/-!
# The X-cube model, part 2: plane sums

An excitation is described by its syndromes: `E` (violated cube terms) and `M 0`, `M 1`, `M 2` (violated vertex terms, `M 0 + M 1 + M 2 = 0`).  Its class modulo
local excitations is given by the sums of `E` and of `M k` over the planes orthogonal to `k`.  They form the module `SV n ιX (VX n)` of reviewer R11, i.e. the
fusion module of the X-cube model in [W, Sec. V].
-/

open Module PC4933

noncomputable section

namespace XC

open R11.Ex (T3 X L sh aug SV VX ιX JX)

variable (n : ℕ)

/-- sums over the planes orthogonal to `k` -/
def pr (k : Fin 3) : Lat T3 (ZMod n) →+ L n := (Finsupp.mapDomain.addMonoidHom (fun g : T3 => g.toAdd k) : (T3 →₀ ZMod n) →+ (ℤ →₀ ZMod n))

theorem pr_sg (k : Fin 3) (g : T3) (v : ZMod n) : pr n k (sg g v) = Finsupp.single (g.toAdd k) v := Finsupp.mapDomain_single

theorem pr_tr (k : Fin 3) (g : T3) (f : Lat T3 (ZMod n)) : pr n k (tr g • f) = sh n (g.toAdd k) (pr n k f) := by
  induction f using lat_induction with
  | h0 => rw [smul_zero, map_zero, map_zero]
  | hadd f f' hf hf' => rw [smul_add, map_add, map_add, map_add, hf, hf']
  | hs h v => rw [tr_sg, pr_sg, pr_sg, R11.Ex.sh_single, mul_apply, add_comm]

theorem pr_D {i k : Fin 3} (h : k ≠ i) (f : Lat T3 (ZMod n)) : pr n k (D i • f) = 0 := by
  rw [D_smul, map_sub, pr_tr, X_apply, ite_eq_right h, R11.Ex.sh_zero, sub_self]

theorem aug_pr (j k : Fin 3) (f : Lat T3 (ZMod n)) : aug n (pr n j f) = aug n (pr n k f) := by
  induction f using lat_induction with
  | h0 => simp only [map_zero]
  | hadd f f' hf hf' => rw [map_add, map_add, map_add, map_add, hf, hf']
  | hs h v => rw [pr_sg, pr_sg, R11.Ex.aug_single, R11.Ex.aug_single]

/-- a function on the line in direction `k` through the origin -/
def li (k : Fin 3) : L n →+ Lat T3 (ZMod n) := (Finsupp.mapDomain.addMonoidHom (fun i : ℤ => X k ^ i) : (ℤ →₀ ZMod n) →+ (T3 →₀ ZMod n))

theorem li_single (k : Fin 3) (i : ℤ) (v : ZMod n) : li n k (Finsupp.single i v) = sg (X k ^ i) v := Finsupp.mapDomain_single

theorem pr_li_same (k : Fin 3) (f : L n) : pr n k (li n k f) = f := by
  induction f using Finsupp.induction_linear with
  | zero => rw [map_zero, map_zero]
  | add f f' hf hf' => rw [map_add, map_add, hf, hf']
  | single i v => rw [li_single, pr_sg, X_zpow_apply, ite_eq_left rfl]

theorem pr_li_ne {j k : Fin 3} (h : j ≠ k) (f : L n) : pr n j (li n k f) = Finsupp.single 0 (aug n f) := by
  induction f using Finsupp.induction_linear with
  | zero => rw [map_zero, map_zero, map_zero, Finsupp.single_zero]
  | add f f' hf hf' => rw [map_add, map_add, map_add, hf, hf', Finsupp.single_add]
  | single i v => rw [li_single, pr_sg, X_zpow_apply, ite_eq_right h, R11.Ex.aug_single]

theorem P_P {i j k : Fin 3} (h : ∀ m : Fin 3, m = i ∨ m = j ∨ m = k) (hi : k ≠ i) (hj : k ≠ j) (f : Lat T3 (ZMod n)) : P i (P j f) = li n k (pr n k f) := by
  induction f using lat_induction with
  | h0 => simp only [map_zero]
  | hadd f f' hf hf' => simp only [map_add, hf, hf']
  | hs g v =>
    have h1 : z0 i (z0 j g) = X k ^ g.toAdd k := T3_ext fun m => by
      rw [z0_apply, z0_apply, X_zpow_apply]
      rcases h m with rfl | rfl | rfl
      · rw [ite_eq_left rfl, ite_eq_right hi.symm]
      · rw [ite_eq_right hj.symm]; split_ifs with a b
        · rfl
        · rfl
        · exact absurd rfl b
      · rw [ite_eq_right hi, ite_eq_right hj, ite_eq_left rfl]
    unfold P; rw [push_sg, push_sg, pr_sg, li_single, h1]

/-! ### the class of an excitation -/

section Theta

variable {n} {N : Type*} [AddCommGroup N] [Module (MonoidAlgebra ℤ T3) N] (E : N →ₗ[MonoidAlgebra ℤ T3] Lat T3 (ZMod n))
  (M : Fin 3 → (N →ₗ[MonoidAlgebra ℤ T3] Lat T3 (ZMod n))) (hM : ∀ x, M 0 x + M 1 x + M 2 x = 0)

/-- the component `j` of the class: `(k, 0)` stands for the sums of `E`, `(k, 1)` for those of `M k` -/
def comp (x : N) (j : JX) : L n := if j.2 = 0 then pr n j.1 (E x) else pr n j.1 (M j.1 x)

theorem comp_zero (x : N) (k : Fin 3) : comp E M x (k, 0) = pr n k (E x) := ite_eq_left rfl
theorem comp_one (x : N) (k : Fin 3) : comp E M x (k, 1) = pr n k (M k x) := ite_eq_right (show ¬ ((1 : Fin 2) = 0) by decide)

include hM in
theorem comp_mem (x : N) : (fun j => comp E M x j : R11.Ex.M n ιX) ∈ SV n ιX (VX n) := by
  refine ⟨?_, ?_, ?_⟩
  · change aug n (comp E M x (0, 0)) = aug n (comp E M x (1, 0))
    rw [comp_zero, comp_zero]; exact aug_pr n _ _ _
  · change aug n (comp E M x (1, 0)) = aug n (comp E M x (2, 0))
    rw [comp_zero, comp_zero]; exact aug_pr n _ _ _
  · change aug n (comp E M x (0, 1)) + aug n (comp E M x (1, 1)) + aug n (comp E M x (2, 1)) = 0
    rw [comp_one, comp_one, comp_one, aug_pr n 1 0, aug_pr n 2 0, ← map_add, ← map_add, ← map_add, ← map_add, hM, map_zero, map_zero]

/-- the class of an excitation in the fusion module of [W, Sec. V] -/
def Θ : N →ₗ[MonoidAlgebra ℤ T3] SV n ιX (VX n) :=
  linOfTr (AddMonoidHom.mk' (fun x => ⟨fun j => comp E M x j, comp_mem E M hM x⟩) (fun x y => R11.Ex.SV_ext n ιX (VX n) fun j => by
      change comp E M (x + y) j = comp E M x j + comp E M y j
      unfold comp; split_ifs <;> rw [map_add, map_add]))
    (fun g x => R11.Ex.SV_ext n ιX (VX n) fun j => by
      rw [R11.Ex.tr_val]
      change comp E M (tr g • x) j = sh n (g.toAdd (ιX j)) (comp E M x j)
      unfold comp; split_ifs <;> rw [map_smul, pr_tr] <;> rfl)

theorem Θ_zero (x : N) (k : Fin 3) : (Θ E M hM x).1 (k, 0) = pr n k (E x) := comp_zero E M x k
theorem Θ_one (x : N) (k : Fin 3) : (Θ E M hM x).1 (k, 1) = pr n k (M k x) := comp_one E M x k

/-- an excitation is trivial in the fusion module if and only if its syndromes are those of a local operator -/
theorem Θ_eq_zero (x : N) : Θ E M hM x = 0 ↔ (∃ q₀ q₁ q₂, E x = D 1 • D 2 • q₀ + D 2 • D 0 • q₁ + D 0 • D 1 • q₂) ∧
    ∃ p₀ p₁ p₂, M 0 x = D 2 • p₂ - D 1 • p₁ ∧ M 1 x = D 0 • p₀ - D 2 • p₂ ∧ M 2 x = D 1 • p₁ - D 0 • p₀ := by
  constructor
  · intro h
    have h0 : ∀ k, pr n k (E x) = 0 := fun k => by rw [← Θ_zero E M hM, h]; rfl
    have h1 : ∀ k, pr n k (M k x) = 0 := fun k => by rw [← Θ_one E M hM, h]; rfl
    refine ⟨exists_of_planes ?_ ?_ ?_, exists_of_planes' (hM x) ?_ ?_ ?_⟩
    · rw [P_P n (k := 2) (by decide) (by decide) (by decide), h0, map_zero]
    · rw [P_P n (k := 0) (by decide) (by decide) (by decide), h0, map_zero]
    · rw [P_P n (k := 1) (by decide) (by decide) (by decide), h0, map_zero]
    · rw [P_P n (k := 0) (by decide) (by decide) (by decide), h1, map_zero]
    · rw [P_P n (k := 1) (by decide) (by decide) (by decide), h1, map_zero]
    · rw [P_P n (k := 2) (by decide) (by decide) (by decide), h1, map_zero]
  · rintro ⟨⟨q₀, q₁, q₂, hE⟩, p₀, p₁, p₂, h0, h1, h2⟩
    refine R11.Ex.SV_ext n ιX (VX n) fun ⟨k, s⟩ => ?_
    change comp E M x (k, s) = 0
    fin_cases s
    · refine (comp_zero E M x k).trans ?_
      rw [hE, map_add, map_add]
      fin_cases k
      · change pr n 0 _ + pr n 0 _ + pr n 0 _ = 0
        rw [pr_D n (by decide), pr_D n (by decide), D_comm 0 1, pr_D n (by decide), add_zero, add_zero]
      · change pr n 1 _ + pr n 1 _ + pr n 1 _ = 0
        rw [D_comm 1 2, pr_D n (by decide), pr_D n (by decide), pr_D n (by decide), add_zero, add_zero]
      · change pr n 2 _ + pr n 2 _ + pr n 2 _ = 0
        rw [pr_D n (by decide), D_comm 2 0, pr_D n (by decide), pr_D n (by decide), add_zero, add_zero]
    · refine (comp_one E M x k).trans ?_
      fin_cases k
      · change pr n 0 (M 0 x) = 0
        rw [h0, map_sub, pr_D n (by decide), pr_D n (by decide), sub_zero]
      · change pr n 1 (M 1 x) = 0
        rw [h1, map_sub, pr_D n (by decide), pr_D n (by decide), sub_zero]
      · change pr n 2 (M 2 x) = 0
        rw [h2, map_sub, pr_D n (by decide), pr_D n (by decide), sub_zero]

/-- every element of the fusion module of [W, Sec. V] is the class of an excitation -/
theorem Θ_surjective (h : ∀ e m₀ m₁ m₂, m₀ + m₁ + m₂ = 0 → ∃ x, E x = e ∧ M 0 x = m₀ ∧ M 1 x = m₁ ∧ M 2 x = m₂) : Function.Surjective (Θ E M hM) := by
  intro y
  obtain ⟨hy1, hy2, hy3⟩ := y.2
  change aug n (y.1 (0, 0)) = aug n (y.1 (1, 0)) at hy1
  change aug n (y.1 (1, 0)) = aug n (y.1 (2, 0)) at hy2
  change aug n (y.1 (0, 1)) + aug n (y.1 (1, 1)) + aug n (y.1 (2, 1)) = 0 at hy3
  let ν : Fin 3 → Lat T3 (ZMod n) := fun k => li n k (y.1 (k, 1)) - sg 1 (aug n (y.1 (k, 1)))
  have hpr1 : ∀ (k : Fin 3) (v : ZMod n), pr n k (sg 1 v) = Finsupp.single 0 v := fun k v => pr_sg n k 1 v
  have hν : ∀ j k, j ≠ k → pr n j (ν k) = 0 := fun j k hjk => by
    change pr n j (li n k (y.1 (k, 1)) - sg 1 (aug n (y.1 (k, 1)))) = 0
    rw [map_sub, pr_li_ne n hjk, hpr1, sub_self]
  have hsg : (sg 1 (aug n (y.1 (0, 1))) + sg 1 (aug n (y.1 (1, 1))) + sg 1 (aug n (y.1 (2, 1))) : Lat T3 (ZMod n)) = 0 := by
    have h1 : ∀ v w : ZMod n, (sg 1 v + sg 1 w : Lat T3 (ZMod n)) = sg 1 (v + w) := fun v w => (Finsupp.single_add (1 : T3) v w).symm
    rw [h1, h1, hy3]; exact Finsupp.single_zero (1 : T3)
  obtain ⟨x, hE, h0, h1, h2⟩ := h (li n 0 (y.1 (0, 0)) + li n 1 (y.1 (1, 0)) + li n 2 (y.1 (2, 0)) - sg 1 (aug n (y.1 (0, 0)) + aug n (y.1 (0, 0))))
    (li n 0 (y.1 (0, 1)) - ν 1) (li n 1 (y.1 (1, 1)) - ν 2) (li n 2 (y.1 (2, 1)) - ν 0) (by
      change (li n 0 (y.1 (0, 1)) - (li n 1 (y.1 (1, 1)) - sg 1 (aug n (y.1 (1, 1))))) + (li n 1 (y.1 (1, 1)) - (li n 2 (y.1 (2, 1)) - sg 1 (aug n (y.1 (2, 1))))) +
        (li n 2 (y.1 (2, 1)) - (li n 0 (y.1 (0, 1)) - sg 1 (aug n (y.1 (0, 1))))) = 0
      rw [← hsg]; abel)
  refine ⟨x, R11.Ex.SV_ext n ιX (VX n) fun ⟨k, s⟩ => ?_⟩
  fin_cases s
  · refine (Θ_zero E M hM x k).trans ?_
    rw [hE, map_sub, map_add, map_add, hpr1]
    fin_cases k
    · change pr n 0 _ + pr n 0 _ + pr n 0 _ - _ = y.1 (0, 0)
      rw [pr_li_same, pr_li_ne n (by decide), pr_li_ne n (by decide), ← hy2, ← hy1, Finsupp.single_add]; abel
    · change pr n 1 _ + pr n 1 _ + pr n 1 _ - _ = y.1 (1, 0)
      rw [pr_li_same, pr_li_ne n (by decide), pr_li_ne n (by decide), ← hy2, ← hy1, Finsupp.single_add]; abel
    · change pr n 2 _ + pr n 2 _ + pr n 2 _ - _ = y.1 (2, 0)
      rw [pr_li_same, pr_li_ne n (by decide), pr_li_ne n (by decide), ← hy1, Finsupp.single_add]; abel
  · refine (Θ_one E M hM x k).trans ?_
    fin_cases k
    · change pr n 0 (M 0 x) = y.1 (0, 1)
      rw [h0, map_sub, pr_li_same, hν 0 1 (by decide), sub_zero]
    · change pr n 1 (M 1 x) = y.1 (1, 1)
      rw [h1, map_sub, pr_li_same, hν 1 2 (by decide), sub_zero]
    · change pr n 2 (M 2 x) = y.1 (2, 1)
      rw [h2, map_sub, pr_li_same, hν 2 0 (by decide), sub_zero]

end Theta

end XC
