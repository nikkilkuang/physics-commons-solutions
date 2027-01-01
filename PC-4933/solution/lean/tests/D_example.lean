import PC4933.Theorem5
import Mathlib.Tactic.FinCases

/-!
Referee R11, file D.  The hypotheses of `PTheory.constraint_group_dual` are satisfiable, with `C ≠ 0` and `W₁ ≠ 0`.

`T = ℤ³`.  `L = ℤ_n[ℤ]` (finitely supported functions `ℤ → ℤ_n`).  For a finite index set `J`, a map `ι : J → {0,1,2}` and a subgroup `V ⊂ ℤ_n^J`
let `SV ⊂ L^J` be the set of the `f = (f_j)` whose vector of coefficient sums `(aug f_j)_j` lies in `V`; `g ∈ ℤ³` shifts `f_j` by `g_{ι j}`.
(The X-cube model is the case `J = {0,1,2} × {e,m}`, `V = {c : c_{0e} = c_{1e} = c_{2e}, Σ_a c_{am} = 0}`, see solution.md, end of Section 4.)
-/

open Module PC4933

noncomputable section

namespace R11.Ex

abbrev T3 : Type := Multiplicative (Fin 3 → ℤ)

/-! ### `L = ℤ_n[ℤ]` -/
section L
variable (n : ℕ)

abbrev L : Type := ℤ →₀ ZMod n

/-- `δ_i ↦ δ_{i+k}` -/
def sh (k : ℤ) : L n ≃+ L n := Finsupp.domCongr (Equiv.addRight k)

theorem sh_single (k i : ℤ) (c : ZMod n) : sh n k (Finsupp.single i c) = Finsupp.single (i + k) c := by
  simp [sh, Finsupp.domCongr]

theorem sh_apply (k i : ℤ) (f : L n) : sh n k f i = f (i - k) := by
  simp [sh, Finsupp.domCongr, Finsupp.equivMapDomain_apply, sub_eq_add_neg]

theorem sh_zero (f : L n) : sh n 0 f = f := by ext i; rw [sh_apply, sub_zero]

theorem sh_add (k l : ℤ) (f : L n) : sh n (k + l) f = sh n k (sh n l f) := by
  ext i; rw [sh_apply, sh_apply, sh_apply]; congr 1; ring

theorem eq_zero_of_sh {k : ℤ} (hk : k ≠ 0) {f : L n} (h : sh n k f = f) : f = 0 := by
  by_contra hf
  have hne : f.support.Nonempty := Finsupp.support_nonempty_iff.mpr hf
  have hstep : ∀ i, f (i + k) = f i := fun i => by
    conv_lhs => rw [← h, sh_apply, add_sub_cancel_right]
  have hstep' : ∀ i, f (i - k) = f i := fun i => by rw [← sh_apply, h]
  rcases lt_or_gt_of_ne hk with hk | hk
  · have h1 := f.support.min'_mem hne
    have h2 : f.support.min' hne + k ∈ f.support := by
      rw [Finsupp.mem_support_iff, hstep]; exact Finsupp.mem_support_iff.mp h1
    have := f.support.min'_le _ h2
    omega
  · have h1 := f.support.max'_mem hne
    have h2 : f.support.max' hne + k ∈ f.support := by
      rw [Finsupp.mem_support_iff, hstep]; exact Finsupp.mem_support_iff.mp h1
    have := f.support.le_max' _ h2
    omega

/-- the sum of the coefficients -/
def aug : L n →+ ZMod n := Finsupp.liftAddHom fun _ => AddMonoidHom.id _

theorem aug_single (i : ℤ) (c : ZMod n) : aug n (Finsupp.single i c) = c := by simp [aug]

theorem aug_sh (k : ℤ) (f : L n) : aug n (sh n k f) = aug n f := by
  have : (aug n).comp (sh n k).toAddMonoidHom = aug n := by
    refine Finsupp.addHom_ext fun i c => ?_
    change aug n (sh n k (Finsupp.single i c)) = _
    rw [sh_single, aug_single, aug_single]
  exact DFunLike.congr_fun this f

/-- the coefficient of `δ_i` -/
def ev (i : ℤ) : L n →+ ZMod n := AddMonoidHom.mk' (fun f => f i) (fun _ _ => rfl)

/-- `Σ_i p_i f_i` -/
def cdot : L n →+ L n →+ ZMod n := Finsupp.liftAddHom fun i =>
  AddMonoidHom.mk' (fun a => (AddMonoidHom.mulLeft a).comp (ev n i)) (fun a b => AddMonoidHom.ext fun f => add_mul a b (f i))

theorem cdot_single (i : ℤ) (a : ZMod n) (f : L n) : cdot n (Finsupp.single i a) f = a * f i := by
  unfold cdot
  rw [Finsupp.liftAddHom_apply_single]; rfl

theorem cdot_comm (p f : L n) : cdot n p f = cdot n f p := by
  have : cdot n = (cdot n).flip := by
    refine Finsupp.addHom_ext fun i a => Finsupp.addHom_ext fun j b => ?_
    rw [AddMonoidHom.flip_apply, cdot_single, cdot_single, Finsupp.single_apply, Finsupp.single_apply]
    by_cases h : i = j
    · subst h; simp [mul_comm]
    · simp [h, Ne.symm h]
  exact DFunLike.congr_fun (DFunLike.congr_fun this p) f

theorem cdot_sh (k : ℤ) (p f : L n) : cdot n (sh n k p) (sh n k f) = cdot n p f := by
  induction p using Finsupp.induction_linear with
  | zero => simp
  | add p q hp hq => rw [map_add, map_add, map_add, AddMonoidHom.add_apply, AddMonoidHom.add_apply, hp, hq]
  | single i a => rw [sh_single, cdot_single, cdot_single, sh_apply, add_sub_cancel_right]

theorem cdot_local (p f : L n) : ∃ N : ℕ, ∀ k : ℤ, (N : ℤ) ≤ |k| → cdot n (sh n k p) f = 0 := by
  induction p using Finsupp.induction_linear with
  | zero => exact ⟨0, fun k _ => by simp⟩
  | add p q hp hq =>
    obtain ⟨N, hN⟩ := hp
    obtain ⟨N', hN'⟩ := hq
    refine ⟨N + N', fun k hk => ?_⟩
    push_cast at hk
    rw [map_add, map_add, AddMonoidHom.add_apply, hN k (by omega), hN' k (by omega), add_zero]
  | single i a =>
    induction f using Finsupp.induction_linear with
    | zero => exact ⟨0, fun k _ => by simp⟩
    | add p q hp hq =>
      obtain ⟨N, hN⟩ := hp
      obtain ⟨N', hN'⟩ := hq
      refine ⟨N + N', fun k hk => ?_⟩
      push_cast at hk
      rw [map_add, hN k (by omega), hN' k (by omega), add_zero]
    | single j b =>
      refine ⟨(|j - i| + 1).toNat, fun k hk => ?_⟩
      have h1 : |j - i| + 1 ≤ |k| := le_trans (Int.self_le_toNat _) hk
      rw [sh_single, cdot_single, Finsupp.single_apply, ite_eq_right, mul_zero]
      intro h
      have : j - i = k := by omega
      rw [this] at h1
      omega

/-- `Σ_{i ≥ j} f_i` -/
def tail (j : ℤ) : L n →+ ZMod n := Finsupp.liftAddHom fun i => if j ≤ i then AddMonoidHom.id _ else 0

theorem tail_single (j i : ℤ) (b : ZMod n) : tail n j (Finsupp.single i b) = if j ≤ i then b else 0 := by
  unfold tail
  rw [Finsupp.liftAddHom_apply_single]
  split_ifs <;> rfl

/-- `σ(p, f) = Σ_{j ≤ i} p_j f_i` -/
def σ : L n →+ L n →+ ZMod n := Finsupp.liftAddHom fun j =>
  AddMonoidHom.mk' (fun a => (AddMonoidHom.mulLeft a).comp (tail n j)) (fun a b => AddMonoidHom.ext fun f => add_mul a b (tail n j f))

theorem σ_single (j : ℤ) (a : ZMod n) (f : L n) : σ n (Finsupp.single j a) f = a * tail n j f := by
  unfold σ
  rw [Finsupp.liftAddHom_apply_single]; rfl

theorem tail_sh (k j : ℤ) (f : L n) : tail n (j + k) (sh n k f) = tail n j f := by
  have : (tail n (j + k)).comp (sh n k).toAddMonoidHom = tail n j := by
    refine Finsupp.addHom_ext fun i c => ?_
    change tail n (j + k) (sh n k (Finsupp.single i c)) = _
    rw [sh_single, tail_single, tail_single]
    exact if_congr (by omega) rfl rfl
  exact DFunLike.congr_fun this f

theorem σ_sh (k : ℤ) (p f : L n) : σ n (sh n k p) (sh n k f) = σ n p f := by
  induction p using Finsupp.induction_linear with
  | zero => simp
  | add p q hp hq => rw [map_add, map_add, map_add, AddMonoidHom.add_apply, AddMonoidHom.add_apply, hp, hq]
  | single i a => rw [sh_single, σ_single, σ_single, tail_sh]

/-- moving `f` far to the right gives the product of the coefficient sums, moving it far to the left gives `0` -/
theorem σ_limits (p f : L n) : ∃ N : ℕ, ∀ k : ℤ, ((N : ℤ) ≤ k → σ n p (sh n k f) = aug n p * aug n f) ∧ (k ≤ -(N : ℤ) → σ n p (sh n k f) = 0) := by
  induction p using Finsupp.induction_linear with
  | zero => exact ⟨0, fun k => by simp⟩
  | add p q hp hq =>
    obtain ⟨N, hN⟩ := hp
    obtain ⟨N', hN'⟩ := hq
    refine ⟨N + N', fun k => ⟨fun hk => ?_, fun hk => ?_⟩⟩
    · push_cast at hk
      rw [map_add, map_add, AddMonoidHom.add_apply, (hN k).1 (by omega), (hN' k).1 (by omega), add_mul]
    · push_cast at hk
      rw [map_add, AddMonoidHom.add_apply, (hN k).2 (by omega), (hN' k).2 (by omega), add_zero]
  | single i a =>
    induction f using Finsupp.induction_linear with
    | zero => exact ⟨0, fun k => by simp⟩
    | add p q hp hq =>
      obtain ⟨N, hN⟩ := hp
      obtain ⟨N', hN'⟩ := hq
      refine ⟨N + N', fun k => ⟨fun hk => ?_, fun hk => ?_⟩⟩
      · push_cast at hk
        rw [map_add, map_add, map_add, (hN k).1 (by omega), (hN' k).1 (by omega), mul_add]
      · push_cast at hk
        rw [map_add, map_add, (hN k).2 (by omega), (hN' k).2 (by omega), add_zero]
    | single j b =>
      refine ⟨(|j - i| + 1).toNat, fun k => ⟨fun hk => ?_, fun hk => ?_⟩⟩
      · have h1 : |j - i| + 1 ≤ k := le_trans (Int.self_le_toNat _) hk
        have h2 := neg_abs_le (j - i)
        rw [sh_single, σ_single, tail_single, aug_single, aug_single, ite_eq_left (by omega)]
      · have h1 : |j - i| + 1 ≤ -k := by have := Int.self_le_toNat (|j - i| + 1); omega
        have h2 := le_abs_self (j - i)
        rw [sh_single, σ_single, tail_single, ite_eq_right (by omega), mul_zero]

/-- `δ_i - δ_{i-1}` -/
def dd (i : ℤ) : L n := Finsupp.single i 1 - Finsupp.single (i - 1) 1

theorem aug_dd (i : ℤ) : aug n (dd n i) = 0 := by unfold dd; rw [map_sub, aug_single, aug_single, sub_self]

theorem sh_dd (k i : ℤ) : sh n k (dd n i) = dd n (i + k) := by
  unfold dd; rw [map_sub, sh_single, sh_single]; congr 2; ring

theorem σ_dd (p : L n) (i : ℤ) : σ n p (dd n i) = p i := by
  induction p using Finsupp.induction_linear with
  | zero => simp
  | add p q hp hq => rw [map_add, AddMonoidHom.add_apply, hp, hq]; rfl
  | single j a =>
    unfold dd
    rw [σ_single, map_sub, tail_single, tail_single, Finsupp.single_apply]
    rcases lt_trichotomy j i with h | h | h
    · rw [ite_eq_left (by omega), ite_eq_left (by omega), ite_eq_right (by omega), sub_self, mul_zero]
    · rw [ite_eq_left (by omega), ite_eq_right (by omega), ite_eq_left h.symm, sub_zero, mul_one]
    · rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_right (by omega), sub_self, mul_zero]

end L

/-! ### the module `L^J` with the action of `ℤ³` given by `ι` -/
section M
variable (n : ℕ) {J : Type} (ι : J → Fin 3)

def M (n : ℕ) {J : Type} (_ : J → Fin 3) : Type := J → L n

instance : AddCommGroup (M n ι) := inferInstanceAs (AddCommGroup (J → L n))

theorem M_ext {f g : M n ι} (h : ∀ j, f j = g j) : f = g := funext h
theorem M_add (f g : M n ι) (j : J) : (f + g) j = f j + g j := rfl
theorem M_sub (f g : M n ι) (j : J) : (f - g) j = f j - g j := rfl
theorem M_zero (j : J) : (0 : M n ι) j = 0 := rfl

/-- `g` shifts the component `j` by the coordinate `g_{ι j}` -/
def ρ : T3 →* AddMonoid.End (M n ι) where
  toFun g := AddMonoidHom.mk' (fun f j => sh n (g.toAdd (ι j)) (f j)) (fun f f' => M_ext n ι fun j => map_add _ _ _)
  map_one' := by
    refine AddMonoidHom.ext fun f => M_ext n ι fun j => ?_
    exact sh_zero n (f j)
  map_mul' g h := by
    refine AddMonoidHom.ext fun f => M_ext n ι fun j => ?_
    exact sh_add n _ _ (f j)

/-- the `ℤ[ℤ³]`-module structure that belongs to the action `ρ` -/
instance : Module (MonoidAlgebra ℤ T3) (M n ι) :=
  Module.compHom (M n ι) (MonoidAlgebra.liftNCRingHom (Int.castRingHom (AddMonoid.End (M n ι))) (ρ n ι) (fun x _ => Int.cast_commute x _))

theorem tr_apply (g : T3) (f : M n ι) (j : J) : (tr g • f : M n ι) j = sh n (g.toAdd (ι j)) (f j) := by
  change (MonoidAlgebra.liftNCRingHom (Int.castRingHom (AddMonoid.End (M n ι))) (ρ n ι) (fun x _ => Int.cast_commute x _)
    (MonoidAlgebra.single g 1)) f j = _
  rw [MonoidAlgebra.liftNCRingHom_single, map_one, one_mul]; rfl

variable [Fintype J] [DecidableEq J]

/-- `f` in the component `j` -/
def inj (j : J) : L n →+ M n ι := AddMonoidHom.single (fun _ : J => L n) j

omit [Fintype J] in
theorem inj_same (j : J) (f : L n) : inj n ι j f j = f := Pi.single_eq_same (M := fun _ : J => L n) j f
omit [Fintype J] in
theorem inj_ne {j k : J} (h : k ≠ j) (f : L n) : inj n ι j f k = 0 := Pi.single_eq_of_ne (M := fun _ : J => L n) h f
theorem M_sum (f : M n ι) : ∑ j, inj n ι j (f j) = f := Finset.univ_sum_single (M := fun _ : J => L n) f

omit [Fintype J] in
theorem tr_inj (g : T3) (j : J) (f : L n) : (tr g • inj n ι j f : M n ι) = inj n ι j (sh n (g.toAdd (ι j)) f) := by
  refine M_ext n ι fun k => ?_
  rw [tr_apply]
  by_cases h : k = j
  · subst h; rw [inj_same, inj_same]
  · rw [inj_ne n ι h, inj_ne n ι h, map_zero]

theorem hom_ext {G : Type} [AddCommGroup G] {φ ψ : M n ι →+ G} (h : ∀ j i c, φ (inj n ι j (Finsupp.single i c)) = ψ (inj n ι j (Finsupp.single i c))) :
    φ = ψ := by
  refine AddMonoidHom.ext fun f => ?_
  rw [← M_sum n ι f, map_sum, map_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  have : φ.comp (inj n ι j) = ψ.comp (inj n ι j) := Finsupp.addHom_ext fun i c => h j i c
  exact DFunLike.congr_fun this (f j)

/-- translation by one step in direction `k` -/
def X (k : Fin 3) : T3 := Multiplicative.ofAdd (Pi.single k 1)

def bas : Basis (Fin 3) ℤ (Additive T3) := Basis.ofEquivFun (AddEquiv.additiveMultiplicative (Fin 3 → ℤ)).toIntLinearEquiv

theorem fgT : Group.FG T3 :=
  GroupFG.iff_add_fg.mpr (Module.Finite.iff_addGroup_fg.mp (Module.Finite.of_basis bas))

variable [NeZero n]

theorem finite_M : Module.Finite (MonoidAlgebra ℤ T3) (M n ι) := by
  set N := Submodule.span (MonoidAlgebra ℤ T3) (Set.range fun j => inj n ι j (Finsupp.single 0 1)) with hN
  have h1 : ∀ j i c, inj n ι j (Finsupp.single i c) ∈ N := by
    intro j i c
    have h2 : inj n ι j (Finsupp.single i c) = c.val • (tr (X (ι j) ^ i) • inj n ι j (Finsupp.single 0 1)) := by
      rw [tr_inj, sh_single, ← map_nsmul, Finsupp.smul_single, nsmul_eq_mul, mul_one, ZMod.natCast_zmod_val]
      congr 2
      simp [X]
    rw [h2]
    exact Submodule.smul_of_tower_mem _ _ (Submodule.smul_mem _ _ (Submodule.subset_span ⟨j, rfl⟩))
  have h3 : N.mkQ.toAddMonoidHom = 0 := hom_ext n ι fun j i c => (Submodule.Quotient.mk_eq_zero N).mpr (h1 j i c)
  have h4 : (⊤ : Submodule (MonoidAlgebra ℤ T3) (M n ι)) = N :=
    (eq_top_iff.mpr fun f _ => (Submodule.Quotient.mk_eq_zero N).mp (DFunLike.congr_fun h3 f)).symm
  exact ⟨h4 ▸ Submodule.fg_span (Set.finite_range _)⟩

theorem noeth_M : IsNoetherian (MonoidAlgebra ℤ T3) (M n ι) := by
  have := fgT
  have := finite_M n ι
  have : IsNoetherianRing (MonoidAlgebra ℤ T3) := Algebra.FiniteType.isNoetherianRing ℤ _
  infer_instance

end M

/-! ### the submodule `SV` and its fusion theory -/
section SV
variable (n : ℕ) {J : Type} (ι : J → Fin 3)

/-- the coefficient sums of all components -/
def augM : M n ι →+ (J → ZMod n) := AddMonoidHom.mk' (fun f j => aug n (f j)) (fun _ _ => funext fun _ => map_add _ _ _)

theorem augM_tr (g : T3) (f : M n ι) : augM n ι (tr g • f) = augM n ι f := by
  funext j; change aug n ((tr g • f : M n ι) j) = aug n (f j); rw [tr_apply, aug_sh]

variable (V : AddSubgroup (J → ZMod n))

def SV : Submodule (MonoidAlgebra ℤ T3) (M n ι) where
  carrier := {f | augM n ι f ∈ V}
  zero_mem' := by change augM n ι 0 ∈ V; rw [map_zero]; exact V.zero_mem
  add_mem' := fun {f g} hf hg => by change augM n ι (f + g) ∈ V; rw [map_add]; exact V.add_mem hf hg
  smul_mem' := by
    intro r f hf
    change augM n ι f ∈ V at hf
    change augM n ι (r • f) ∈ V
    induction r using MonoidAlgebra.induction_on with
    | of g => have := augM_tr n ι g f; rw [this]; exact hf
    | add r s hr hs => rw [add_smul, map_add]; exact V.add_mem hr hs
    | smul z r hr => rw [smul_assoc, map_zsmul]; exact V.zsmul_mem hr z

theorem tr_val (g : T3) (x : SV n ι V) (j : J) : (tr g • x).1 j = sh n (g.toAdd (ι j)) (x.1 j) := tr_apply n ι g x.1 j

theorem SV_ext {x y : SV n ι V} (h : ∀ j, x.1 j = y.1 j) : x = y := Subtype.ext (M_ext n ι h)

theorem mem_stab_iff (x : SV n ι V) (g : T3) : g ∈ (stab x : Subgroup T3) ↔ ∀ j, x.1 j ≠ 0 → g.toAdd (ι j) = 0 := by
  rw [mem_stab]
  constructor
  · intro h j hj
    have h1 := tr_val n ι V g x j
    rw [h] at h1
    by_contra hne
    exact hj (eq_zero_of_sh n hne h1.symm)
  · intro h
    refine SV_ext n ι V fun j => ?_
    rw [tr_val]
    by_cases hj : x.1 j = 0
    · rw [hj, map_zero]
    · rw [h j hj, sh_zero]

/-- `ℤ³ ⊂ ℝ³` -/
def emb : Additive T3 →+ (Fin 3 → ℝ) := AddMonoidHom.mk' (fun g i => ((g.toMul.toAdd i : ℤ) : ℝ)) (fun g h => funext fun i => by
  change (((g.toMul.toAdd i + h.toMul.toAdd i : ℤ)) : ℝ) = _
  rw [Int.cast_add]; rfl)

theorem emb_apply (g : T3) (i : Fin 3) : emb (Additive.ofMul g) i = ((g.toAdd i : ℤ) : ℝ) := rfl

theorem bas_apply (k : Fin 3) : bas k = Additive.ofMul (X k) := by
  unfold bas; rw [Basis.coe_ofEquivFun]; rfl

theorem emb_X (k : Fin 3) : emb (Additive.ofMul (X k)) = Pi.single k 1 := by
  funext i
  rw [emb_apply]
  change (((Pi.single k 1 : Fin 3 → ℤ) i : ℤ) : ℝ) = _
  by_cases h : i = k
  · subst h; rw [Pi.single_eq_same, Pi.single_eq_same, Int.cast_one]
  · rw [Pi.single_eq_of_ne h, Pi.single_eq_of_ne h, Int.cast_zero]

theorem emb_bas : LinearIndependent ℝ (emb ∘ bas) := by
  have : emb ∘ bas = Pi.basisFun ℝ (Fin 3) := by
    funext k
    rw [Function.comp_apply, bas_apply, emb_X, Pi.basisFun_apply]
  rw [this]; exact (Pi.basisFun ℝ (Fin 3)).linearIndependent

theorem X_pow (k i : Fin 3) (m : ℕ) : (X k ^ m).toAdd i = m * (Pi.single k 1 : Fin 3 → ℤ) i := by
  rw [toAdd_pow, Pi.smul_apply, nsmul_eq_mul]; rfl

variable [Fintype J] [DecidableEq J] [NeZero n]

omit [Fintype J] [DecidableEq J] [NeZero n] in
theorem n_smul_eq (x : SV n ι V) : n • x = 0 := by
  refine SV_ext n ι V fun j => Finsupp.ext fun i => ?_
  change n • (x.1 j i) = 0
  rw [nsmul_eq_mul, ZMod.natCast_self, zero_mul]

/-- the fusion theory -/
def fus : FusionTheory T3 (SV n ι V) where
  basis := bas
  fg := by
    have := noeth_M n ι
    exact Module.Finite.of_fg (IsNoetherian.noetherian _)
  finite_order x := ⟨n, NeZero.pos n, n_smul_eq n ι V x⟩
  no_fully_mobile x h := by
    obtain ⟨e⟩ := h
    have := Module.Free.of_basis bas
    have := Module.Finite.of_basis bas
    have h1 : finrank ℤ (lat (stab x : Subgroup T3)) = 3 := finrank_lat e
    have h2 : finrank ℤ (lat (⊤ : Subgroup T3)) = 3 := by
      have : lat (⊤ : Subgroup T3) = ⊤ := by ext x; exact ⟨fun _ => trivial, fun _ => trivial⟩
      rw [this, finrank_top, finrank_eq_card_basis bas, Fintype.card_fin]
    refine SV_ext n ι V fun j => ?_
    obtain ⟨m, hm, hX⟩ := exists_pow_mem (le_top : (stab x : Subgroup T3) ≤ ⊤) (h1.trans h2.symm) (Subgroup.mem_top (X (ι j)))
    by_contra hne
    have := (mem_stab_iff n ι V x _).mp hX j hne
    rw [X_pow, Pi.single_eq_same] at this
    omega
  η := emb
  η_basis := emb_bas

/-- the coordinate plane `v_k = 0` -/
def pl (k : Fin 3) : Submodule ℝ (Fin 3 → ℝ) := LinearMap.ker (LinearMap.proj k : (Fin 3 → ℝ) →ₗ[ℝ] ℝ)

theorem mem_pl {k : Fin 3} {v : Fin 3 → ℝ} : v ∈ pl k ↔ v k = 0 := Iff.rfl

theorem finrank_pl (k : Fin 3) : finrank ℝ (pl k) = 2 := by
  have h := LinearMap.finrank_range_add_finrank_ker (LinearMap.proj k : (Fin 3 → ℝ) →ₗ[ℝ] ℝ)
  rw [LinearMap.range_eq_top.mpr (LinearMap.proj_surjective k), finrank_top, finrank_self, finrank_fin_fun] at h
  unfold pl; omega

/-- a nonzero sector with components only in the direction `k` is a planon in the plane `v_k = 0` -/
theorem planon_of {x : SV n ι V} {k : Fin 3} (hx : x ≠ 0) (h : ∀ j, ι j ≠ k → x.1 j = 0) :
    (fus n ι V).IsPlanon x ∧ (fus n ι V).orientation x = pl k := by
  have ho : (fus n ι V).orientation x = pl k := by
    apply le_antisymm
    · refine Submodule.span_le.mpr ?_
      rintro _ ⟨g, hg, rfl⟩
      obtain ⟨j, hj⟩ : ∃ j, x.1 j ≠ 0 := by
        by_contra hno; push Not at hno; exact hx (SV_ext n ι V hno)
      have hk : ι j = k := by by_contra hne; exact hj (h j hne)
      have h1 := (mem_stab_iff n ι V x g).mp hg j hj
      change ((g.toAdd k : ℤ) : ℝ) = 0
      rw [← hk, h1, Int.cast_zero]
    · intro v hv
      rw [← Finset.univ_sum_single v]
      refine Submodule.sum_mem _ fun i _ => ?_
      by_cases hik : i = k
      · subst hik; rw [mem_pl.mp hv, Pi.single_zero]; exact Submodule.zero_mem _
      · have h1 : (Pi.single i (v i) : Fin 3 → ℝ) = v i • emb (Additive.ofMul (X i)) := by
          rw [emb_X, ← Pi.single_smul, smul_eq_mul, mul_one]
        rw [h1]
        refine Submodule.smul_mem _ _ (Submodule.subset_span ⟨X i, (mem_stab_iff n ι V x _).mpr fun j hj => ?_, rfl⟩)
        have hk : ι j = k := by by_contra hne; exact hj (h j hne)
        rw [hk]; exact Pi.single_eq_of_ne (Ne.symm hik) _
  exact ⟨((fus n ι V).isPlanon_iff x).mpr (by rw [ho, finrank_pl]), ho⟩

/-- the nonzero components of an element of `S_a` all belong to one direction -/
theorem comp_eq {a : (fus n ι V).Orientation} {p : SV n ι V} (hp : p ∈ (fus n ι V).planonModule a) {j j' : J}
    (hj : p.1 j ≠ 0) (hj' : p.1 j' ≠ 0) : ι j = ι j' := by
  by_contra hne
  have hle : a.1 ≤ (fus n ι V).orientation p := by
    rw [← (fus n ι V).spanR_Ta a]; exact (fus n ι V).spanR_mono ((fus n ι V).Ta_le_stab hp)
  have h2 := Submodule.finrank_mono hle
  rw [(fus n ι V).finrank_plane a] at h2
  obtain ⟨k, hk⟩ : ∃ k : Fin 3, ∀ i, i ≠ ι j → i ≠ ι j' → i = k := by
    revert hne; generalize ι j = a; generalize ι j' = b; revert a b; decide
  have h3 : (fus n ι V).orientation p ≤ Submodule.span ℝ {(Pi.single k 1 : Fin 3 → ℝ)} := by
    refine Submodule.span_le.mpr ?_
    rintro _ ⟨g, hg, rfl⟩
    have hg' := (mem_stab_iff n ι V p g).mp hg
    have h4 := hg' j hj
    have h5 := hg' j' hj'
    rw [SetLike.mem_coe, Submodule.mem_span_singleton]
    refine ⟨((g.toAdd k : ℤ) : ℝ), funext fun i => ?_⟩
    change ((g.toAdd k : ℤ) : ℝ) * (Pi.single k (1 : ℝ) : Fin 3 → ℝ) i = ((g.toAdd i : ℤ) : ℝ)
    by_cases hik : i = k
    · subst hik; rw [Pi.single_eq_same, mul_one]
    · rw [Pi.single_eq_of_ne hik, mul_zero]
      have : i = ι j ∨ i = ι j' := by by_contra hh; push Not at hh; exact hik (hk i hh.1 hh.2)
      rcases this with h | h
      · rw [h, h4, Int.cast_zero]
      · rw [h, h5, Int.cast_zero]
  have h4 := Submodule.finrank_mono h3
  rw [finrank_span_singleton (by intro h; have := congrFun h k; rw [Pi.single_eq_same] at this; exact one_ne_zero this)] at h4
  omega

end SV

/-! ### the p-theory -/
section PT
variable (n : ℕ) {J : Type} (ι : J → Fin 3) (V : AddSubgroup (J → ZMod n)) [Fintype J] (τ : J → J)

/-- `⟨p, x⟩ = Σ_j Σ_i p_j(i) x_{τ j}(i)` -/
def dot : SV n ι V →+ SV n ι V →+ ZMod n :=
  AddMonoidHom.mk' (fun p => AddMonoidHom.mk' (fun x => ∑ j, cdot n (p.1 j) (x.1 (τ j))) (fun x y => by
      rw [← Finset.sum_add_distrib]; exact Finset.sum_congr rfl fun j _ => map_add _ _ _))
    (fun p q => AddMonoidHom.ext fun x => by
      change ∑ j, cdot n (p.1 j + q.1 j) (x.1 (τ j)) = ∑ j, cdot n (p.1 j) (x.1 (τ j)) + ∑ j, cdot n (q.1 j) (x.1 (τ j))
      rw [← Finset.sum_add_distrib]; exact Finset.sum_congr rfl fun j _ => by rw [map_add, AddMonoidHom.add_apply])

theorem dot_apply (p x : SV n ι V) : dot n ι V τ p x = ∑ j, cdot n (p.1 j) (x.1 (τ j)) := rfl

theorem toAdd_zpow' (g : T3) (i : ℤ) (k : Fin 3) : (g ^ i).toAdd k = i * g.toAdd k := by
  rw [toAdd_zpow, Pi.smul_apply, smul_eq_mul]

variable [DecidableEq J] [NeZero n] (hτ : ∀ j, τ (τ j) = j) (hι : ∀ j, ι (τ j) = ι j)

/-- the p-theory with module `SV` -/
def pth : PTheory T3 (SV n ι V) where
  toFusionTheory := fus n ι V
  n := n
  n_pos := NeZero.pos n
  n_smul := n_smul_eq n ι V
  pair a := (dot n ι V τ).comp ((fus n ι V).planonModule a).subtype.toAddMonoidHom
  pair_symm a p p' := by
    change dot n ι V τ p.1 p'.1 = dot n ι V τ p'.1 p.1
    rw [dot_apply, dot_apply, ← Equiv.sum_comp (Function.Involutive.toPerm τ hτ)]
    refine Finset.sum_congr rfl fun j _ => ?_
    change cdot n (p.1.1 (τ j)) (p'.1.1 (τ (τ j))) = _
    rw [hτ, cdot_comm]
  pair_inv a g p x := by
    change dot n ι V τ (tr g • p.1) (tr g • x) = dot n ι V τ p.1 x
    rw [dot_apply, dot_apply]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [tr_val, tr_val, hι, cdot_sh]
  pair_local a p x g h := by
    have key : ∀ j, p.1.1 j = 0 ∨ g.toAdd (ι j) ≠ 0 := by
      intro j
      by_contra hno
      push Not at hno
      refine one_ne_zero (h 1 (Subtype.ext ?_))
      change tr (g ^ (1 : ℤ)) • p.1 = p.1
      rw [zpow_one]
      refine (mem_stab_iff n ι V p.1 g).mpr fun j' hj' => ?_
      rw [← comp_eq n ι V p.2 hno.1 hj']; exact hno.2
    choose N hN using fun j => cdot_local n (p.1.1 j) (x.1 (τ j))
    refine ⟨∑ j, N j, fun i hi => ?_⟩
    change dot n ι V τ (tr (g ^ i) • p.1) x = 0
    rw [dot_apply]
    refine Finset.sum_eq_zero fun j _ => ?_
    rw [tr_val]
    rcases key j with h0 | h0
    · rw [h0, map_zero, map_zero, AddMonoidHom.zero_apply]
    · refine hN j _ ?_
      rw [toAdd_zpow', abs_mul]
      have h1 : (N j : ℤ) ≤ (∑ j, N j : ℕ) := by exact_mod_cast Finset.single_le_sum (f := N) (fun _ _ => Nat.zero_le _) (Finset.mem_univ j)
      have h2 : 1 ≤ |g.toAdd (ι j)| := Int.one_le_abs h0
      calc (N j : ℤ) ≤ |i| := h1.trans hi
        _ = |i| * 1 := (mul_one _).symm
        _ ≤ |i| * |g.toAdd (ι j)| := mul_le_mul_of_nonneg_left h2 (abs_nonneg i)

/-- the element of `SV` with the single component `f`, `aug f = 0`, in place `j` -/
def one (j : J) (f : L n) (hf : aug n f = 0) : SV n ι V := ⟨inj n ι j f, by
  change augM n ι (inj n ι j f) ∈ V
  have : augM n ι (inj n ι j f) = 0 := by
    funext k
    change aug n (inj n ι j f k) = 0
    by_cases h : k = j
    · subst h; rw [inj_same, hf]
    · rw [inj_ne n ι h, map_zero]
  rw [this]; exact V.zero_mem⟩

omit [Fintype J] [NeZero n] in
theorem one_same (j : J) (f : L n) (hf : aug n f = 0) : (one n ι V j f hf).1 j = f := inj_same n ι j f
omit [Fintype J] [NeZero n] in
theorem one_ne {j k : J} (h : k ≠ j) (f : L n) (hf : aug n f = 0) : (one n ι V j f hf).1 k = 0 := inj_ne n ι h f

/-- a nonzero `one j f` is a planon, so it lies in some `S_a` -/
theorem one_mem (j : J) (f : L n) (hf : aug n f = 0) (h0 : f ≠ 0) : ∃ a : (fus n ι V).Orientation, one n ι V j f hf ∈ (fus n ι V).planonModule a := by
  have h1 : one n ι V j f hf ≠ 0 := by
    intro h; apply h0; rw [← one_same n ι V j f hf, h]; rfl
  have h2 := planon_of n ι V (k := ι j) h1 (fun j' hj' => one_ne n ι V (by rintro rfl; exact hj' rfl) f hf)
  exact ⟨⟨_, _, h2.1, rfl⟩, Submodule.subset_span ⟨h2.1, rfl⟩⟩

theorem pth_modular : (pth n ι V τ hτ hι).PlanonModular := by
  intro x hx
  obtain ⟨j, hj⟩ : ∃ j, x.1 j ≠ 0 := by
    by_contra hno; push Not at hno; exact hx (SV_ext n ι V hno)
  obtain ⟨i, hi⟩ := Finsupp.ne_iff.mp hj
  obtain ⟨i', hi'⟩ := Infinite.exists_notMem_finset (x.1 j).support
  have hi'' : x.1 j i' = 0 := Finsupp.notMem_support_iff.mp hi'
  have haug : aug n (Finsupp.single i 1 - Finsupp.single i' 1) = 0 := by rw [map_sub, aug_single, aug_single, sub_self]
  have hval : cdot n (Finsupp.single i 1 - Finsupp.single i' 1) (x.1 j) = x.1 j i := by
    rw [map_sub, AddMonoidHom.sub_apply, cdot_single, cdot_single, hi'', one_mul, mul_zero, sub_zero]
  have h0 : (Finsupp.single i 1 - Finsupp.single i' 1 : L n) ≠ 0 := by
    intro h; rw [h, map_zero, AddMonoidHom.zero_apply] at hval; exact hi hval.symm
  obtain ⟨a, ha⟩ := one_mem n ι V (τ j) _ haug h0
  refine ⟨a, ⟨_, ha⟩, ?_⟩
  change dot n ι V τ (one n ι V (τ j) _ haug) x ≠ 0
  rw [dot_apply, Finset.sum_eq_single (τ j)]
  · rw [one_same, hτ, hval]; exact hi
  · intro j' _ hj'; rw [one_ne n ι V hj', map_zero, AddMonoidHom.zero_apply]
  · intro h; exact absurd (Finset.mem_univ _) h

/-- the diagonal translation -/
def tt : T3 := Multiplicative.ofAdd (fun _ => 1)

theorem tt_zpow (k : ℤ) (i : Fin 3) : (tt ^ k).toAdd i = k := by
  rw [toAdd_zpow']; exact mul_one k

/-- `tt` lies in none of the planes -/
theorem tt_transverse (a : (fus n ι V).Orientation) : (fus n ι V).η (Additive.ofMul tt) ∉ a.1 := by
  obtain ⟨p, hp, ho⟩ := a.2
  intro hmem
  obtain ⟨m, hm, h⟩ := (fus n ι V).exists_pow_stab hp ho (u := tt) hmem
  have hp0 : p ≠ 0 := by
    rintro rfl
    obtain ⟨a', ha'⟩ : ∃ a : (fus n ι V).Orientation, a.1 = (fus n ι V).orientation (0 : SV n ι V) := ⟨⟨_, _, hp, rfl⟩, rfl⟩
    -- the orientation of `0` is everything
    have h1 := (fus n ι V).finrank_plane a'
    have h2 : (fus n ι V).orientation (0 : SV n ι V) = ⊤ := by
      rw [eq_top_iff, ← (Pi.basisFun ℝ (Fin 3)).span_eq, Submodule.span_le]
      rintro _ ⟨k, rfl⟩
      refine Submodule.subset_span ⟨X k, by rw [mem_stab, smul_zero], ?_⟩
      rw [Pi.basisFun_apply]; exact (emb_X k).symm
    rw [ha', h2, finrank_top, finrank_fin_fun] at h1
    omega
  apply hp0
  refine SV_ext n ι V fun j => ?_
  by_contra hj
  have := (mem_stab_iff n ι V p _).mp h j hj
  rw [← zpow_natCast, tt_zpow] at this
  omega

end PT

/-! ### the isomorphism `S ≅ S^⋆` -/
section Dual
variable (n : ℕ) {J : Type} (ι : J → Fin 3) (V : AddSubgroup (J → ZMod n)) [Fintype J] (τ : J → J) (ε : J → ZMod n)

/-- `β(x, y) = Σ_j ε_j σ(x_j, y_{τ j})` -/
def β : SV n ι V →+ SV n ι V →+ ZMod n :=
  AddMonoidHom.mk' (fun p => AddMonoidHom.mk' (fun x => ∑ j, ε j * σ n (p.1 j) (x.1 (τ j))) (fun x y => by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => ?_
      change ε j * σ n (p.1 j) (x.1 (τ j) + y.1 (τ j)) = _
      rw [map_add, mul_add]))
    (fun p q => AddMonoidHom.ext fun x => by
      change ∑ j, ε j * σ n (p.1 j + q.1 j) (x.1 (τ j)) = ∑ j, ε j * σ n (p.1 j) (x.1 (τ j)) + ∑ j, ε j * σ n (q.1 j) (x.1 (τ j))
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun j _ => by rw [map_add, AddMonoidHom.add_apply, mul_add])

theorem β_apply (p x : SV n ι V) : β n ι V τ ε p x = ∑ j, ε j * σ n (p.1 j) (x.1 (τ j)) := rfl

theorem β_inv (hι : ∀ j, ι (τ j) = ι j) (g : T3) (p x : SV n ι V) : β n ι V τ ε (tr g • p) (tr g • x) = β n ι V τ ε p x := by
  rw [β_apply, β_apply]
  exact Finset.sum_congr rfl fun j _ => by rw [tr_val, tr_val, hι, σ_sh]

variable (hτ : ∀ j, τ (τ j) = j) (hι : ∀ j, ι (τ j) = ι j) (hε : ∀ j, ε j * ε j = 1)
  (hV : ∀ c, c ∈ V ↔ ∀ d ∈ V, ∑ j, ε j * (c j * d (τ j)) = 0)

include hV in
/-- `β(x, ·)` is local along `tt`: for shifts far to the right `β` is the form `b(aug x, aug y)`, which vanishes on `V` -/
theorem β_local (x y : SV n ι V) : {k : ℤ | β n ι V τ ε x (tr (tt ^ k) • y) ≠ 0}.Finite := by
  choose N hN using fun j => σ_limits n (x.1 j) (y.1 (τ j))
  refine (Set.finite_Icc (-((∑ j, N j : ℕ) : ℤ)) ((∑ j, N j : ℕ) : ℤ)).subset ?_
  intro k hk
  by_contra hout
  apply hk
  have hNj : ∀ j, (N j : ℤ) ≤ (∑ j, N j : ℕ) := fun j => by
    exact_mod_cast Finset.single_le_sum (f := N) (fun _ _ => Nat.zero_le _) (Finset.mem_univ j)
  rw [Set.mem_Icc, not_and_or, not_le, not_le] at hout
  have h1 : β n ι V τ ε x (tr (tt ^ k) • y) = ∑ j, ε j * σ n (x.1 j) (sh n k (y.1 (τ j))) := by
    rw [β_apply]
    exact Finset.sum_congr rfl fun j _ => by rw [tr_val, tt_zpow]
  rw [h1]
  rcases hout with h | h
  · refine Finset.sum_eq_zero fun j _ => ?_
    rw [(hN j k).2 (by have := hNj j; omega), mul_zero]
  · have h2 := (hV (augM n ι x.1)).mp x.2 (augM n ι y.1) y.2
    rw [← h2]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [(hN j k).1 (by have := hNj j; omega)]; rfl

variable [DecidableEq J] [NeZero n]

/-- `(δ_i - δ_{i-1})` in the component `j` -/
def D (j : J) (i : ℤ) : SV n ι V := one n ι V j (dd n i) (aug_dd n i)

omit [Fintype J] [NeZero n] in
theorem tr_D (k : ℤ) (j : J) (i : ℤ) : tr (tt ^ k) • D n ι V j i = D n ι V j (i + k) := by
  refine SV_ext n ι V fun j' => ?_
  rw [tr_val, tt_zpow]
  unfold D
  by_cases h : j' = j
  · subst h; rw [one_same, one_same, sh_dd]
  · rw [one_ne n ι V h, one_ne n ι V h, map_zero]

include hτ in
omit [NeZero n] in
theorem β_D (x : SV n ι V) (j : J) (i : ℤ) : β n ι V τ ε x (D n ι V (τ j) i) = ε j * x.1 j i := by
  rw [β_apply, Finset.sum_eq_single j]
  · unfold D; rw [one_same, σ_dd]
  · intro j' _ hj'
    unfold D
    rw [one_ne n ι V (by intro h; apply hj'; rw [← hτ j', h, hτ]), map_zero, mul_zero]
  · intro h; exact absurd (Finset.mem_univ _) h

/-- `f ↦ tt f - f`, as a map from all of `L^J` to `SV` -/
def δ : M n ι →+ SV n ι V := AddMonoidHom.mk' (fun f => ⟨tr tt • f - f, by
    change augM n ι (tr tt • f - f) ∈ V
    rw [map_sub, augM_tr, sub_self]; exact V.zero_mem⟩) (fun f g => Subtype.ext (by
    change tr tt • (f + g) - (f + g) = (tr tt • f - f) + (tr tt • g - g)
    rw [smul_add]; abel))

omit [Fintype J] in
theorem δ_single (j : J) (i : ℤ) (c : ZMod n) : δ n ι V (inj n ι j (Finsupp.single i c)) = c.val • D n ι V j (i + 1) := by
  refine SV_ext n ι V fun j' => ?_
  change (tr tt • inj n ι j (Finsupp.single i c) : M n ι) j' - inj n ι j (Finsupp.single i c) j' = c.val • (D n ι V j (i + 1)).1 j'
  rw [tr_inj]
  unfold D
  by_cases h : j' = j
  · subst h
    rw [inj_same, inj_same, one_same, sh_single]
    change Finsupp.single (i + 1) c - Finsupp.single i c = c.val • dd n (i + 1)
    unfold dd
    rw [smul_sub, Finsupp.smul_single, Finsupp.smul_single, nsmul_eq_mul, mul_one, ZMod.natCast_zmod_val, add_sub_cancel_right]
  · rw [inj_ne n ι h, inj_ne n ι h, one_ne n ι V h, smul_zero, sub_zero]

/-- a local functional that vanishes on all `D j i` is zero -/
theorem eq_zero_of_D {ψ : SV n ι V →+ QZ} (hψ : ψ ∈ localDual (SV n ι V) tt) (h : ∀ j i, ψ (D n ι V j i) = 0) : ψ = 0 := by
  have h1 : ψ.comp (δ n ι V) = 0 := hom_ext n ι fun j i c => by
    rw [AddMonoidHom.comp_apply, δ_single, map_nsmul, h, smul_zero]; rfl
  have h2 : ∀ y : SV n ι V, ψ (tr tt • y) = ψ y := fun y => by
    have := DFunLike.congr_fun h1 y.1
    change ψ (tr tt • y - y) = 0 at this
    rw [map_sub] at this
    exact sub_eq_zero.mp this
  have h3 : ∀ (k : ℕ) (y : SV n ι V), ψ (tr (tt ^ k) • y) = ψ y := by
    intro k
    induction k with
    | zero => intro y; exact congrArg ψ ((congrArg (fun g => tr g • y) (pow_zero tt)).trans (tr_one_smul y))
    | succ k ih =>
      intro y
      have h4 : tr (tt ^ (k + 1)) • y = tr (tt ^ k) • tr tt • y := (congrArg (fun g => tr g • y) (pow_succ tt k)).trans (tr_mul_smul (tt ^ k) tt y)
      rw [h4, ih, h2]
  refine AddMonoidHom.ext fun y => ?_
  obtain ⟨k, hk⟩ := ((hψ y).preimage (f := fun k : ℕ => (k : ℤ)) (Nat.cast_injective.injOn)).infinite_compl.nonempty
  have hk' : ψ (tr (tt ^ (k : ℤ)) • y) = 0 := by by_contra hne; exact hk hne
  rw [zpow_natCast, h3] at hk'
  exact hk'

omit [NeZero n] in
theorem aug_eq_finsum (f : L n) : aug n f = ∑ᶠ i, f i := by
  induction f using Finsupp.induction_linear with
  | zero => simp
  | add p q hp hq =>
    rw [map_add, hp, hq]
    exact (finsum_add_distrib p.hasFiniteSupport q.hasFiniteSupport).symm
  | single i a =>
    rw [aug_single, finsum_eq_single _ i (fun j hj => by rw [Finsupp.single_apply, ite_eq_right hj]), Finsupp.single_eq_same]

/-- `Φ : S → S^⋆` as a homomorphism -/
def Φhom : SV n ι V →+ localDual (SV n ι V) tt :=
  AddMonoidHom.mk' (fun x => ⟨(frac n).comp (β n ι V τ ε x), fun y => (β_local n ι V τ ε hV x y).subset fun k hk h => hk (by
      rw [AddMonoidHom.comp_apply, h, map_zero])⟩)
    (fun x y => Subtype.ext (AddMonoidHom.ext fun z => by
      change frac n (β n ι V τ ε (x + y) z) = frac n (β n ι V τ ε x z) + frac n (β n ι V τ ε y z)
      rw [map_add, AddMonoidHom.add_apply, map_add]))

omit [DecidableEq J] in
theorem Φhom_apply (x y : SV n ι V) : (Φhom n ι V τ ε hV x).1 y = frac n (β n ι V τ ε x y) := rfl

include hτ hε in
theorem Φ_injective : Function.Injective (Φhom n ι V τ ε hV) := by
  rw [injective_iff_map_eq_zero]
  intro x hx
  refine SV_ext n ι V fun j => Finsupp.ext fun i => ?_
  have h1 : frac n (β n ι V τ ε x (D n ι V (τ j) i)) = 0 := by rw [← Φhom_apply n ι V τ ε hV, hx]; rfl
  have h2 := (injective_iff_map_eq_zero _).mp (frac_injective n) _ h1
  rw [β_D n ι V τ ε hτ] at h2
  have h3 := congrArg (fun z => ε j * z) h2
  simp only [mul_zero, ← mul_assoc, hε, one_mul] at h3
  exact h3

include hτ hε in
theorem Φ_surjective : Function.Surjective (Φhom n ι V τ ε hV) := by
  rintro ⟨φ, hφ⟩
  -- `φ` has values in `(1/n)ℤ/ℤ`
  choose φ' hφ' using fun y => exists_frac n (φ y) (by rw [← map_nsmul, n_smul_eq, map_zero])
  have hfin : ∀ j, {i : ℤ | φ' (D n ι V (τ j) i) ≠ 0}.Finite := by
    intro j
    refine (hφ (D n ι V (τ j) 0)).subset fun i hi h => hi ?_
    rw [tr_D, zero_add, ← hφ'] at h
    exact (injective_iff_map_eq_zero _).mp (frac_injective n) _ h
  let xs : J → L n := fun j => Finsupp.ofSupportFinite (fun i => ε j * φ' (D n ι V (τ j) i)) ((hfin j).subset fun i hi h => hi (by
    change ε j * φ' (D n ι V (τ j) i) = 0
    rw [h, mul_zero]))
  have hxs : ∀ j i, xs j i = ε j * φ' (D n ι V (τ j) i) := fun j i => rfl
  have hxs' : ∀ j i, ε j * xs j i = φ' (D n ι V (τ j) i) := fun j i => by rw [hxs, ← mul_assoc, hε, one_mul]
  -- the trace of `φ` on `D (τ j) 0` is `ε_j aug x_j`
  have htr : ∀ j, trace tt φ (D n ι V (τ j) 0) = frac n (ε j * aug n (xs j)) := by
    intro j
    have h1 : ε j * aug n (xs j) = ∑ᶠ i, φ' (D n ι V (τ j) i) := by
      rw [aug_eq_finsum, mul_finsum' _ _ (xs j).hasFiniteSupport]
      exact finsum_congr fun i => hxs' j i
    rw [h1, AddMonoidHom.map_finsum _ (hfin j)]
    unfold trace
    refine finsum_congr fun i => ?_
    rw [hφ', tr_D, zero_add]
  have hmem : (fun j => xs j : M n ι) ∈ SV n ι V := by
    change (fun j => aug n (xs j)) ∈ V
    rw [hV]
    intro d hd
    let y : SV n ι V := ⟨fun j => Finsupp.single (-1) (d j), by
      change (fun j => aug n (Finsupp.single (-1) (d j))) ∈ V
      simp only [aug_single]; exact hd⟩
    have h1 : tr tt • y - y = ∑ j, (d j).val • D n ι V j 0 := by
      have h2 : tr tt • y - y = δ n ι V y.1 := rfl
      rw [h2, ← M_sum n ι y.1, map_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      change δ n ι V (inj n ι j (Finsupp.single (-1) (d j))) = _
      rw [δ_single]; rfl
    have h3 := trace_sub_eq_zero hφ y
    let tφ : SV n ι V →+ QZ := AddMonoidHom.mk' (trace tt φ) (trace_add hφ)
    change tφ (tr tt • y - y) = 0 at h3
    rw [h1, map_sum, ← Equiv.sum_comp (Function.Involutive.toPerm τ hτ)] at h3
    have h4 : ∀ j, tφ ((d (τ j)).val • D n ι V (τ j) 0) = frac n (ε j * (aug n (xs j) * d (τ j))) := by
      intro j
      rw [map_nsmul]
      change (d (τ j)).val • trace tt φ (D n ι V (τ j) 0) = _
      rw [htr, ← map_nsmul, nsmul_eq_mul, ZMod.natCast_zmod_val]
      congr 1; ring
    have h5 : frac n (∑ j, ε j * (aug n (xs j) * d (τ j))) = 0 := by
      rw [map_sum, ← h3]
      exact Finset.sum_congr rfl fun j _ => (h4 j).symm
    exact (injective_iff_map_eq_zero _).mp (frac_injective n) _ h5
  refine ⟨⟨_, hmem⟩, Subtype.ext ?_⟩
  -- the difference is local and vanishes on all `D j i`
  have h6 : φ - (Φhom n ι V τ ε hV ⟨_, hmem⟩).1 = 0 := by
    refine eq_zero_of_D n ι V (AddSubgroup.sub_mem _ hφ (Φhom n ι V τ ε hV ⟨_, hmem⟩).2) fun j i => ?_
    rw [AddMonoidHom.sub_apply, Φhom_apply, sub_eq_zero, ← hφ']
    have := β_D n ι V τ ε hτ ⟨_, hmem⟩ (τ j) i
    rw [hτ] at this
    rw [this]
    change _ = frac n (ε (τ j) * xs (τ j) i)
    rw [hxs', hτ]
  exact (sub_eq_zero.mp h6).symm

include hτ hι hε hV in
/-- all hypotheses of the main theorem hold together -/
theorem exists_Φ : ∃ Φ : SV n ι V ≃+ localDual (SV n ι V) tt, ∀ (g : T3) (x y : SV n ι V), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y) := by
  refine ⟨AddEquiv.ofBijective (Φhom n ι V τ ε hV) ⟨Φ_injective n ι V τ ε hτ hε hV, Φ_surjective n ι V τ ε hτ hε hV⟩, fun g x y => ?_⟩
  change frac n (β n ι V τ ε (tr g • x) y) = frac n (β n ι V τ ε x (tr g⁻¹ • y))
  have h1 : tr g • (tr g⁻¹ • y) = y := by
    refine SV_ext n ι V fun j => ?_
    rw [tr_val, tr_val, ← sh_add]
    have : g.toAdd (ι j) + (g⁻¹).toAdd (ι j) = 0 := by rw [toAdd_inv, Pi.neg_apply, add_neg_cancel]
    rw [this, sh_zero]
  rw [← β_inv n ι V τ ε hι g x (tr g⁻¹ • y), h1]

end Dual

/-! ### `W₁ ≅ V` -/
section Wone
variable (n : ℕ) {J : Type} (ι : J → Fin 3) (V : AddSubgroup (J → ZMod n))

/-- the sectors all of whose coefficient sums vanish -/
def Z : Submodule (MonoidAlgebra ℤ T3) (SV n ι V) := Submodule.comap (SV n ι V).subtype (SV n ι ⊥)

theorem mem_Z (x : SV n ι V) : x ∈ Z n ι V ↔ augM n ι x.1 = 0 := by
  change augM n ι x.1 ∈ (⊥ : AddSubgroup (J → ZMod n)) ↔ _
  exact AddSubgroup.mem_bot

def aV : SV n ι V →+ V := AddMonoidHom.mk' (fun x => ⟨augM n ι x.1, x.2⟩) (fun x y => Subtype.ext (map_add (augM n ι) x.1 y.1))

theorem aV_surjective : Function.Surjective (aV n ι V) := by
  rintro ⟨c, hc⟩
  have h : augM n ι (fun j => Finsupp.single 0 (c j) : M n ι) = c := funext fun j => aug_single n 0 (c j)
  exact ⟨⟨fun j => Finsupp.single 0 (c j), by change augM n ι _ ∈ V; rw [h]; exact hc⟩, Subtype.ext h⟩

variable [Fintype J] [DecidableEq J] [NeZero n] (hax : ∀ c ∈ V, ∀ k : Fin 3, (∀ j, ι j ≠ k → c j = 0) → c = 0)

include hax in
/-- every component of an `a`-planon has coefficient sum zero -/
theorem aug_planon {a : (fus n ι V).Orientation} {p : SV n ι V} (hp : p ∈ (fus n ι V).planonModule a) : augM n ι p.1 = 0 := by
  by_cases h0 : ∃ j, p.1 j ≠ 0
  · obtain ⟨j0, hj0⟩ := h0
    refine hax _ p.2 (ι j0) fun j hj => ?_
    have : p.1 j = 0 := by by_contra hne; exact hj (comp_eq n ι V hp hne hj0)
    change aug n (p.1 j) = 0
    rw [this, map_zero]
  · push Not at h0
    funext j; change aug n (p.1 j) = 0; rw [h0, map_zero]

include hax in
theorem iSup_planon : ⨆ a, (fus n ι V).planonModule a = Z n ι V := by
  apply le_antisymm
  · exact iSup_le fun a p hp => (mem_Z n ι V p).mpr (aug_planon n ι V hax hp)
  · intro x hx
    have hx' : ∀ j, aug n (x.1 j) = 0 := fun j => congrFun ((mem_Z n ι V x).mp hx) j
    have h1 : x = ∑ j, one n ι V j (x.1 j) (hx' j) := by
      apply Subtype.ext
      have : (∑ j, one n ι V j (x.1 j) (hx' j)).1 = ∑ j, inj n ι j (x.1 j) :=
        map_sum (SV n ι V).subtype (fun j => one n ι V j (x.1 j) (hx' j)) Finset.univ
      rw [this, M_sum]
    rw [h1]
    refine Submodule.sum_mem _ fun j _ => ?_
    by_cases h0 : x.1 j = 0
    · have : one n ι V j (x.1 j) (hx' j) = 0 := SV_ext n ι V fun k => by
        by_cases h : k = j
        · subst h; rw [one_same, h0]; rfl
        · rw [one_ne n ι V h]; rfl
      rw [this]; exact Submodule.zero_mem _
    · obtain ⟨a, ha⟩ := one_mem n ι V j _ (hx' j) h0
      exact Submodule.mem_iSup_of_mem a ha

/-- `W₁ = S / Σ S_a` is `V` -/
def W₁_equiv : (fus n ι V).W₁ ≃+ V :=
  (QuotientAddGroup.quotientAddEquivOfEq (show (⨆ a, (fus n ι V).planonModule a).toAddSubgroup = (aV n ι V).ker by
      rw [iSup_planon n ι V hax]
      ext x
      exact (mem_Z n ι V x).trans (Subtype.ext_iff (a1 := aV n ι V x) (a2 := 0)).symm)).trans
    (QuotientAddGroup.quotientKerEquivOfSurjective _ (aV_surjective n ι V))

end Wone

/-! ### the X-cube model of [W, Sec. V], with the braiding given there -/
section XCube
variable (n : ℕ)

/-- `(μ, 0)`: X-excitations (fractons), `(μ, 1)`: Z-excitations (lineons), `μ = x, y, z` -/
abbrev JX : Type := Fin 3 × Fin 2
def ιX : JX → Fin 3 := Prod.fst
def τX : JX → JX := fun j => (j.1, j.2.rev)

/-- the constraints of [W, Sec. V]: `aug q^X_x = aug q^X_y = aug q^X_z`, `Σ_μ aug q^Z_μ = 0` -/
def VX : AddSubgroup (JX → ZMod n) where
  carrier := {c | c (0, 0) = c (1, 0) ∧ c (1, 0) = c (2, 0) ∧ c (0, 1) + c (1, 1) + c (2, 1) = 0}
  zero_mem' := by simp
  add_mem' := by
    rintro c d ⟨h1, h2, h3⟩ ⟨h4, h5, h6⟩
    refine ⟨?_, ?_, ?_⟩
    · rw [Pi.add_apply, Pi.add_apply, h1, h4]
    · rw [Pi.add_apply, Pi.add_apply, h2, h5]
    · rw [Pi.add_apply, Pi.add_apply, Pi.add_apply]; linear_combination h3 + h6
  neg_mem' := by
    rintro c ⟨h1, h2, h3⟩
    refine ⟨?_, ?_, ?_⟩
    · rw [Pi.neg_apply, Pi.neg_apply, h1]
    · rw [Pi.neg_apply, Pi.neg_apply, h2]
    · rw [Pi.neg_apply, Pi.neg_apply, Pi.neg_apply]; linear_combination -h3

theorem mem_VX {c : JX → ZMod n} : c ∈ VX n ↔ c (0, 0) = c (1, 0) ∧ c (1, 0) = c (2, 0) ∧ c (0, 1) + c (1, 1) + c (2, 1) = 0 := Iff.rfl

theorem τX_τX (j : JX) : τX (τX j) = j := by unfold τX; simp
theorem ιX_τX (j : JX) : ιX (τX j) = ιX j := rfl

theorem sum_JX {G : Type} [AddCommMonoid G] (f : JX → G) :
    ∑ j, f j = (f (0, 0) + f (0, 1)) + (f (1, 0) + f (1, 1)) + (f (2, 0) + f (2, 1)) := by
  rw [Fintype.sum_prod_type, Fin.sum_univ_three, Fin.sum_univ_two, Fin.sum_univ_two, Fin.sum_univ_two]

/-- `V` is its own orthogonal complement for the form that pairs `(μ, 0)` with `(μ, 1)` -/
theorem VX_dual (c : JX → ZMod n) : c ∈ VX n ↔ ∀ d ∈ VX n, ∑ j, (1 : JX → ZMod n) j * (c j * d (τX j)) = 0 := by
  have hr0 : (0 : Fin 2).rev = 1 := rfl
  have hr1 : (1 : Fin 2).rev = 0 := rfl
  have hs : ∀ d : JX → ZMod n, ∑ j, (1 : JX → ZMod n) j * (c j * d (τX j)) =
      (c (0, 0) * d (0, 1) + c (0, 1) * d (0, 0)) + (c (1, 0) * d (1, 1) + c (1, 1) * d (1, 0)) + (c (2, 0) * d (2, 1) + c (2, 1) * d (2, 0)) := by
    intro d
    rw [sum_JX]
    simp only [Pi.one_apply, one_mul, τX, hr0, hr1]
  constructor
  · rintro ⟨h1, h2, h3⟩ d ⟨h4, h5, h6⟩
    rw [hs, h1, h2, h4, h5]
    linear_combination c (2, 0) * h6 + d (2, 0) * h3
  · intro h
    refine ⟨?_, ?_, ?_⟩
    · let d : JX → ZMod n := fun j => if j = (0, 1) then 1 else if j = (1, 1) then -1 else 0
      have hd : d ∈ VX n := ⟨by simp [d], by simp [d], by simp [d]⟩
      have := (hs d).symm.trans (h d hd)
      simp [d] at this
      linear_combination this
    · let d : JX → ZMod n := fun j => if j = (1, 1) then 1 else if j = (2, 1) then -1 else 0
      have hd : d ∈ VX n := ⟨by simp [d], by simp [d], by simp [d]⟩
      have := (hs d).symm.trans (h d hd)
      simp [d] at this
      linear_combination this
    · let d : JX → ZMod n := fun j => if j.2 = 0 then 1 else 0
      have hd : d ∈ VX n := ⟨by simp [d], by simp [d], by simp [d]⟩
      have := (hs d).symm.trans (h d hd)
      simp [d] at this
      linear_combination this

/-- `V` contains no nonzero vector with components in one direction only -/
theorem VX_ax (c : JX → ZMod n) (hc : c ∈ VX n) (k : Fin 3) (h : ∀ j, ιX j ≠ k → c j = 0) : c = 0 := by
  obtain ⟨h1, h2, h3⟩ := hc
  have h' : ∀ μ s, μ ≠ k → c (μ, s) = 0 := fun μ s hμ => h (μ, s) hμ
  funext ⟨μ, s⟩
  fin_cases k
  · have a1 := h' 1 0 (by decide); have a2 := h' 2 0 (by decide); have a3 := h' 1 1 (by decide); have a4 := h' 2 1 (by decide)
    rw [a1] at h1; rw [a3, a4, add_zero, add_zero] at h3
    fin_cases μ <;> fin_cases s <;> first | exact h1 | exact a1 | exact a2 | exact a3 | exact a4 | exact h3
  · have a1 := h' 0 0 (by decide); have a2 := h' 2 0 (by decide); have a3 := h' 0 1 (by decide); have a4 := h' 2 1 (by decide)
    rw [a2] at h2; rw [a3, a4, add_zero, zero_add] at h3
    fin_cases μ <;> fin_cases s <;> first | exact h2 | exact a1 | exact a2 | exact a3 | exact a4 | exact h3
  · have a1 := h' 0 0 (by decide); have a2 := h' 1 0 (by decide); have a3 := h' 0 1 (by decide); have a4 := h' 1 1 (by decide)
    rw [a2] at h2; rw [a3, a4, add_zero, zero_add] at h3
    fin_cases μ <;> fin_cases s <;> first | exact h2.symm | exact a1 | exact a2 | exact a3 | exact a4 | exact h3

/-- `V ≅ ℤ_n³` -/
def VX_equiv : VX n ≃+ ZMod n × ZMod n × ZMod n where
  toFun c := (c.1 (0, 0), c.1 (0, 1), c.1 (1, 1))
  invFun u := ⟨fun j => if j.2 = 0 then u.1 else if j.1 = 0 then u.2.1 else if j.1 = 1 then u.2.2 else -(u.2.1 + u.2.2), by
    refine ⟨by simp, by simp, ?_⟩
    simp⟩
  left_inv := by
    rintro ⟨c, h1, h2, h3⟩
    apply Subtype.ext
    funext ⟨μ, s⟩
    fin_cases μ <;> fin_cases s
    · rfl
    · rfl
    · exact h1
    · rfl
    · exact h1.trans h2
    · change -(c (0, 1) + c (1, 1)) = c (2, 1); linear_combination -h3
  right_inv u := rfl
  map_add' c d := rfl

variable [NeZero n]

/-- the braiding of [W, Sec. V]: `Φ_μ(Δ q^X_μ) = (q^Z_μ)^*`, `Φ_μ(Δ̄ q^Z_μ) = (q^X_μ)^*`, `Δ = 1 - t`.  For `p^X = (1 - t) u` one has
`u_i = Σ_{j ≤ i} p^X_j`, so `⟨p^X, x^Z⟩ = Σ_i u_i x^Z_i = σ(p^X, x^Z)`; in the same way `⟨p^Z, x^X⟩ = σ(x^X, p^Z)`. -/
def brX : SV n ιX (VX n) →+ SV n ιX (VX n) →+ ZMod n :=
  AddMonoidHom.mk' (fun p => AddMonoidHom.mk' (fun x => ∑ μ : Fin 3, (σ n (p.1 (μ, 0)) (x.1 (μ, 1)) + σ n (x.1 (μ, 0)) (p.1 (μ, 1)))) (fun x y => by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun μ _ => ?_
      change σ n (p.1 (μ, 0)) (x.1 (μ, 1) + y.1 (μ, 1)) + σ n (x.1 (μ, 0) + y.1 (μ, 0)) (p.1 (μ, 1)) = _
      rw [map_add, map_add, AddMonoidHom.add_apply]; abel))
    (fun p q => AddMonoidHom.ext fun x => by
      change ∑ μ : Fin 3, (σ n (p.1 (μ, 0) + q.1 (μ, 0)) (x.1 (μ, 1)) + σ n (x.1 (μ, 0)) (p.1 (μ, 1) + q.1 (μ, 1))) =
        ∑ μ : Fin 3, (σ n (p.1 (μ, 0)) (x.1 (μ, 1)) + σ n (x.1 (μ, 0)) (p.1 (μ, 1))) +
        ∑ μ : Fin 3, (σ n (q.1 (μ, 0)) (x.1 (μ, 1)) + σ n (x.1 (μ, 0)) (q.1 (μ, 1)))
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun μ _ => ?_
      rw [map_add, map_add, AddMonoidHom.add_apply]; abel)

omit [NeZero n] in
theorem brX_apply (p x : SV n ιX (VX n)) :
    brX n p x = ∑ μ : Fin 3, (σ n (p.1 (μ, 0)) (x.1 (μ, 1)) + σ n (x.1 (μ, 0)) (p.1 (μ, 1))) := rfl

omit [NeZero n] in
/-- `σ(t^k p, f)` and `σ(f, t^k p)` vanish for large `|k|` if `aug p = 0` -/
theorem σ_local (p f : L n) (hp : aug n p = 0) : ∃ N : ℕ, ∀ k : ℤ, (N : ℤ) ≤ |k| → σ n (sh n k p) f = 0 ∧ σ n f (sh n k p) = 0 := by
  obtain ⟨N, hN⟩ := σ_limits n p f
  obtain ⟨N', hN'⟩ := σ_limits n f p
  have hs : ∀ k, σ n (sh n k p) f = σ n p (sh n (-k) f) := fun k => by
    rw [← σ_sh n (-k), ← sh_add, neg_add_cancel, sh_zero]
  refine ⟨N + N', fun k hk => ?_⟩
  push_cast at hk
  rcases le_or_gt 0 k with h | h
  · rw [abs_of_nonneg h] at hk
    refine ⟨?_, ?_⟩
    · rw [hs, (hN _).2 (by omega)]
    · rw [(hN' _).1 (by omega), hp, mul_zero]
  · rw [abs_of_neg h] at hk
    refine ⟨?_, ?_⟩
    · rw [hs, (hN _).1 (by omega), hp, zero_mul]
    · rw [(hN' _).2 (by omega)]

/-- the p-theory of the `ℤ_n` X-cube model -/
def xcube : PTheory T3 (SV n ιX (VX n)) where
  toFusionTheory := fus n ιX (VX n)
  n := n
  n_pos := NeZero.pos n
  n_smul := n_smul_eq n ιX (VX n)
  pair a := (brX n).comp ((fus n ιX (VX n)).planonModule a).subtype.toAddMonoidHom
  pair_symm a p p' := by
    change brX n p.1 p'.1 = brX n p'.1 p.1
    rw [brX_apply, brX_apply]
    exact Finset.sum_congr rfl fun μ _ => add_comm _ _
  pair_inv a g p x := by
    change brX n (tr g • p.1) (tr g • x) = brX n p.1 x
    rw [brX_apply, brX_apply]
    refine Finset.sum_congr rfl fun μ _ => ?_
    rw [tr_val, tr_val, tr_val, tr_val]
    change σ n (sh n (g.toAdd μ) _) (sh n (g.toAdd μ) _) + σ n (sh n (g.toAdd μ) _) (sh n (g.toAdd μ) _) = _
    rw [σ_sh, σ_sh]
  pair_local a p x g h := by
    have key : ∀ j, p.1.1 j = 0 ∨ g.toAdd (ιX j) ≠ 0 := by
      intro j
      by_contra hno
      push Not at hno
      refine one_ne_zero (h 1 (Subtype.ext ?_))
      change tr (g ^ (1 : ℤ)) • p.1 = p.1
      rw [zpow_one]
      refine (mem_stab_iff n ιX (VX n) p.1 g).mpr fun j' hj' => ?_
      rw [← comp_eq n ιX (VX n) p.2 hno.1 hj']; exact hno.2
    have haug : ∀ j, aug n (p.1.1 j) = 0 := fun j => congrFun (aug_planon n ιX (VX n) (VX_ax n) p.2) j
    choose N hN using fun j : JX => σ_local n (p.1.1 j) (x.1 (τX j)) (haug j)
    refine ⟨∑ j, N j, fun i hi => ?_⟩
    have hz : ∀ j, σ n (sh n ((g ^ i).toAdd (ιX j)) (p.1.1 j)) (x.1 (τX j)) = 0 ∧ σ n (x.1 (τX j)) (sh n ((g ^ i).toAdd (ιX j)) (p.1.1 j)) = 0 := by
      intro j
      rcases key j with h0 | h0
      · rw [h0, map_zero, map_zero, map_zero, AddMonoidHom.zero_apply]; exact ⟨rfl, rfl⟩
      · refine hN j _ ?_
        rw [toAdd_zpow', abs_mul]
        have h1 : (N j : ℤ) ≤ (∑ j, N j : ℕ) := by exact_mod_cast Finset.single_le_sum (f := N) (fun _ _ => Nat.zero_le _) (Finset.mem_univ j)
        have h2 : 1 ≤ |g.toAdd (ιX j)| := Int.one_le_abs h0
        calc (N j : ℤ) ≤ |i| := h1.trans hi
          _ = |i| * 1 := (mul_one _).symm
          _ ≤ |i| * |g.toAdd (ιX j)| := mul_le_mul_of_nonneg_left h2 (abs_nonneg i)
    change brX n (tr (g ^ i) • p.1) x = 0
    rw [brX_apply]
    refine Finset.sum_eq_zero fun μ _ => ?_
    rw [tr_val, tr_val]
    have h1 := (hz (μ, 0)).1
    have h2 := (hz (μ, 1)).2
    change σ n _ (x.1 (μ, 1)) = 0 at h1
    change σ n (x.1 (μ, 0)) _ = 0 at h2
    rw [h1, h2, add_zero]

/-- the X-cube model is planon-modular -/
theorem xcube_modular : (xcube n).PlanonModular := by
  intro x hx
  obtain ⟨⟨μ, s⟩, hj⟩ : ∃ j, x.1 j ≠ 0 := by
    by_contra hno; push Not at hno; exact hx (SV_ext n ιX (VX n) hno)
  obtain ⟨i, hi⟩ := Finsupp.ne_iff.mp hj
  have hdd0 : ∀ i, dd n i ≠ 0 := by
    intro i' h
    -- `n ≠ 1`, because `x ≠ 0`
    have h1 := σ_dd n (Finsupp.single i' (x.1 (μ, s) i)) i'
    rw [h, map_zero, Finsupp.single_eq_same] at h1
    exact hi h1.symm
  -- a planon of the other type detects `x`
  suffices H : ∃ i', brX n (one n ιX (VX n) (μ, s.rev) (dd n i') (aug_dd n i')) x ≠ 0 by
    obtain ⟨i', hi'⟩ := H
    obtain ⟨a, ha⟩ := one_mem n ιX (VX n) (μ, s.rev) (dd n i') (aug_dd n i') (hdd0 i')
    exact ⟨a, ⟨_, ha⟩, hi'⟩
  have hs2 : ∀ (f : L n) (i : ℤ), σ n (dd n (i + 1)) f = - f i := by
    intro f i
    induction f using Finsupp.induction_linear with
    | zero => simp
    | add p q hp hq => rw [map_add, hp, hq]; change _ = -(p i + q i); ring
    | single j b =>
      unfold dd
      rw [map_sub, AddMonoidHom.sub_apply, σ_single, σ_single, tail_single, tail_single, add_sub_cancel_right, Finsupp.single_apply, one_mul, one_mul]
      rcases lt_trichotomy j i with h | h | h
      · rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_right (by omega), sub_self, neg_zero]
      · rw [ite_eq_right (by omega), ite_eq_left (by omega), ite_eq_left h.symm, zero_sub]
      · rw [ite_eq_left (by omega), ite_eq_left (by omega), ite_eq_right (by omega), sub_self, neg_zero]
  have hcomp : ∀ (s' : Fin 2) (f : L n) (hf : aug n f = 0), brX n (one n ιX (VX n) (μ, s') f hf) x =
      σ n ((one n ιX (VX n) (μ, s') f hf).1 (μ, 0)) (x.1 (μ, 1)) + σ n (x.1 (μ, 0)) ((one n ιX (VX n) (μ, s') f hf).1 (μ, 1)) := by
    intro s' f hf
    rw [brX_apply, Finset.sum_eq_single μ]
    · intro μ' _ hμ
      rw [one_ne n ιX (VX n) (by intro h; exact hμ (congrArg Prod.fst h)), one_ne n ιX (VX n) (by intro h; exact hμ (congrArg Prod.fst h)),
        map_zero, map_zero, AddMonoidHom.zero_apply, add_zero]
    · intro h; exact absurd (Finset.mem_univ _) h
  fin_cases s
  · -- `x^X_μ(i) ≠ 0`: take `p^Z_μ = δ_i - δ_{i-1}`
    refine ⟨i, ?_⟩
    rw [hcomp]
    change σ n ((one n ιX (VX n) (μ, 1) (dd n i) (aug_dd n i)).1 (μ, 0)) (x.1 (μ, 1)) +
      σ n (x.1 (μ, 0)) ((one n ιX (VX n) (μ, 1) (dd n i) (aug_dd n i)).1 (μ, 1)) ≠ 0
    rw [one_same, one_ne n ιX (VX n) (by simp), map_zero, AddMonoidHom.zero_apply, zero_add, σ_dd]
    exact hi
  · -- `x^Z_μ(i) ≠ 0`: take `p^X_μ = δ_{i+1} - δ_i`
    refine ⟨i + 1, ?_⟩
    rw [hcomp]
    change σ n ((one n ιX (VX n) (μ, 0) (dd n (i + 1)) (aug_dd n (i + 1))).1 (μ, 0)) (x.1 (μ, 1)) +
      σ n (x.1 (μ, 0)) ((one n ιX (VX n) (μ, 0) (dd n (i + 1)) (aug_dd n (i + 1))).1 (μ, 1)) ≠ 0
    rw [one_same, one_ne n ιX (VX n) (by simp), map_zero, add_zero, hs2]
    exact neg_ne_zero.mpr hi

/-- **Non-vacuity.**  The `ℤ_n` X-cube model satisfies all hypotheses of `PTheory.constraint_group_dual`, for every `n ≥ 1`, and there
`C ≅ W₁ ≅ ℤ_n³`, as in [W, Table III]. -/
theorem xcube_satisfies_all : (xcube n).PlanonModular ∧
    ∃ t : T3, (∀ a : (xcube n).Orientation, (xcube n).η (Additive.ofMul t) ∉ a.1) ∧
      ∃ Φ : SV n ιX (VX n) ≃+ localDual (SV n ιX (VX n)) t,
        (∀ (g : T3) (x y : SV n ιX (VX n)), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) ∧
        Nonempty ((xcube n).W₁ ≃+ ZMod n × ZMod n × ZMod n) ∧ Nonempty ((xcube n).C ≃+ ZMod n × ZMod n × ZMod n) := by
  obtain ⟨Φ, hΦ⟩ := exists_Φ n ιX (VX n) τX 1 τX_τX ιX_τX (fun _ => one_mul 1) (VX_dual n)
  have hW : (xcube n).W₁ ≃+ ZMod n × ZMod n × ZMod n := (W₁_equiv n ιX (VX n) (VX_ax n)).trans (VX_equiv n)
  obtain ⟨-, -, -, -, ⟨e⟩⟩ := (xcube n).constraint_group_dual (xcube_modular n) tt (tt_transverse n ιX (VX n)) Φ hΦ
  exact ⟨xcube_modular n, tt, tt_transverse n ιX (VX n), Φ, hΦ, ⟨hW⟩, ⟨e.trans hW⟩⟩

end XCube

end R11.Ex

#print axioms R11.Ex.xcube_satisfies_all
