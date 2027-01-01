import Ex2
/-! Negative control: the p-theory of Section 9 of `solution.md` (the X-cube lineon module, `n = 2`) is a planon-modular `PTheory` with `C ≇ W₁` -/
open PC4933 Module
noncomputable section
namespace Neg
open Ex

abbrev Pol := ℤ →₀ F2

/-- multiplication by `t^c` -/
def shp (c : ℤ) : Pol →ₗ[ℤ] Pol := Finsupp.lmapDomain F2 ℤ (c + ·)
theorem shp_apply (c k : ℤ) (f : Pol) : shp c f k = f (-c + k) := by
  have h := Finsupp.mapDomain_apply_of_injective (add_right_injective c) f (-c + k)
  rw [add_neg_cancel_left] at h
  exact h
theorem shp_single (c k : ℤ) (u : F2) : shp c (Finsupp.single k u) = Finsupp.single (c + k) u := Finsupp.mapDomain_single

def act : T →* Module.End ℤ (Fin 3 → Pol) where
  toFun g := LinearMap.pi fun a => (shp (cd a g)) ∘ₗ LinearMap.proj a
  map_one' := LinearMap.ext fun f => funext fun a => Finsupp.ext fun k => by
    change shp (cd a 1) (f a) k = f a k
    rw [shp_apply, cd_one, neg_zero, zero_add]
  map_mul' g h := LinearMap.ext fun f => funext fun a => Finsupp.ext fun k => by
    change shp (cd a (g * h)) (f a) k = shp (cd a g) (shp (cd a h) (f a)) k
    rw [shp_apply, shp_apply, shp_apply, cd_mul]; congr 1; ring

/-- `⊕_a ℤ₂[t_a^±]`, the translation `g` acts on the component `a` by the power `cd a g` of `t_a` -/
def MMod := Fin 3 → Pol
instance : AddCommGroup MMod := inferInstanceAs (AddCommGroup (Fin 3 → Pol))
instance : Module (MonoidAlgebra ℤ T) MMod := Module.compHom (Fin 3 → Pol) (MonoidAlgebra.lift ℤ (Module.End ℤ (Fin 3 → Pol)) T act).toRingHom

theorem tr_comp (g : T) (f : MMod) (a : Fin 3) : (tr g • f) a = shp (cd a g) (f a) := by
  change ((MonoidAlgebra.lift ℤ (Module.End ℤ (Fin 3 → Pol)) T act) (MonoidAlgebra.of ℤ T g) f) a = _
  rw [MonoidAlgebra.lift_of]; rfl

/-- the value at `t = 1` -/
def eps : Pol →+ F2 := Finsupp.liftAddHom fun _ => AddMonoidHom.id F2
theorem eps_single (k : ℤ) (u : F2) : eps (Finsupp.single k u) = u := by unfold eps; rw [Finsupp.liftAddHom_apply_single]; rfl
theorem eps_shp (c : ℤ) (f : Pol) : eps (shp c f) = eps f := by
  induction f using Finsupp.induction_linear with
  | zero => rw [map_zero]
  | add f g hf hg => rw [map_add, map_add, map_add, hf, hg]
  | single k u => rw [shp_single, eps_single, eps_single]

def tot : MMod →+ F2 := AddMonoidHom.mk' (fun f => eps (f 0) + eps (f 1) + eps (f 2)) (fun f g => by
  change eps (f 0 + g 0) + eps (f 1 + g 1) + eps (f 2 + g 2) = _
  rw [map_add, map_add, map_add]; abel)
theorem tot_apply (f : MMod) : tot f = eps (f 0) + eps (f 1) + eps (f 2) := rfl
theorem tot_tr (g : T) (f : MMod) : tot (tr g • f) = tot f := by
  rw [tot_apply, tr_comp, tr_comp, tr_comp, eps_shp, eps_shp, eps_shp]; rfl

/-- the module of Section 9: `f_1(1) + f_2(1) + f_3(1) = 0` -/
def SS : Submodule (MonoidAlgebra ℤ T) MMod where
  carrier := {f | tot f = 0}
  zero_mem' := map_zero tot
  add_mem' := fun {f g} hf hg => (map_add tot f g).trans (by rw [show tot f = 0 from hf, show tot g = 0 from hg, add_zero])
  smul_mem' := fun r f hf => by
    change tot (r • f) = 0
    induction r using MonoidAlgebra.induction_on with
    | of g => exact (tot_tr g f).trans hf
    | add r s hr hs => rw [add_smul, map_add, hr, hs, add_zero]
    | smul z r hr => rw [smul_assoc, map_zsmul, hr, smul_zero]
abbrev S := ↥SS

theorem S_ext {x y : S} (h : ∀ a, x.1 a = y.1 a) : x = y := Subtype.ext (funext h)
theorem trS (g : T) (x : S) (a : Fin 3) : (tr g • x).1 a = shp (cd a g) (x.1 a) := tr_comp g x.1 a

theorem shp_zero (f : Pol) : shp 0 f = f := Finsupp.ext fun k => by rw [shp_apply, neg_zero, zero_add]
/-- no nonzero polynomial is periodic -/
theorem shp_fix {c : ℤ} (hc : c ≠ 0) {f : Pol} (h : shp c f = f) : f = 0 := by
  refine periodic_zero f (c + ·) (fun k n m hnm => ?_) (fun k => ?_)
  · have it : ∀ n : ℕ, (c + ·)^[n] k = n * c + k := fun n => by
      induction n with
      | zero => rw [Nat.cast_zero, zero_mul, zero_add]; rfl
      | succ n ih => rw [Function.iterate_succ_apply', ih]; push_cast; ring
    have h1 : (n : ℤ) * c + k = m * c + k := (it n).symm.trans (hnm.trans (it m))
    exact_mod_cast mul_right_cancel₀ hc (add_right_cancel h1)
  · conv_lhs => rw [← h, shp_apply, neg_add_cancel_left]

theorem stab_iff (x : S) (g : T) : tr g • x = x ↔ ∀ a, x.1 a ≠ 0 → cd a g = 0 := by
  constructor
  · intro h a ha
    by_contra hne
    exact ha (shp_fix hne (by rw [← trS, h]))
  · intro h
    refine S_ext fun a => ?_
    rw [trS]
    by_cases ha : x.1 a = 0
    · rw [ha, map_zero]
    · rw [h a ha, shp_zero]

/-! ### ranks of stabilizers -/

theorem eq_one {g : T} (h : ∀ c, cd c g = 0) : g = 1 := T_ext (h 0) (h 1) (h 2)

theorem rank_le (H : Subgroup T) (m : ℕ) (cs : Fin m → Fin 3) (h : ∀ g ∈ H, (∀ k, cd (cs k) g = 0) → g = 1) : finrank ℤ (lat H) ≤ m := by
  let f : Additive T →ₗ[ℤ] (Fin m → ℤ) := (AddMonoidHom.mk' (fun g k => cd (cs k) g.toMul) (fun _ _ => rfl)).toIntLinearMap
  have h1 := LinearMap.finrank_le_finrank_of_injective (f := f ∘ₗ (lat H).subtype) (by
    rw [injective_iff_map_eq_zero]
    intro g hg
    exact Subtype.ext (h g.1.toMul g.2 fun k => congrFun hg k))
  rwa [finrank_fin_fun] at h1

theorem le_rank (H : Subgroup T) (m : ℕ) (w : (Fin m → ℤ) →+ (Fin 3 → ℤ)) (hw : Function.Injective w) (h : ∀ v, (Multiplicative.ofAdd (w v) : T) ∈ H) :
    m ≤ finrank ℤ (lat H) := by
  have : Module.Finite ℤ (Additive T) := Module.Finite.of_basis bT
  let f : (Fin m → ℤ) →ₗ[ℤ] lat H := (AddMonoidHom.mk' (fun v => ⟨Additive.ofMul (Multiplicative.ofAdd (w v)), h v⟩) (fun v v' => Subtype.ext (by
    change Additive.ofMul (Multiplicative.ofAdd (w (v + v'))) = _
    rw [map_add]; rfl))).toIntLinearMap
  have h1 := LinearMap.finrank_le_finrank_of_injective (f := f) (fun v v' hv => hw (congrArg (fun g : lat H => Multiplicative.toAdd g.1.toMul) hv))
  rwa [finrank_fin_fun] at h1

/-- a nonzero sector is not fully mobile -/
theorem rank_le_two {x : S} {a : Fin 3} (ha : x.1 a ≠ 0) : finrank ℤ (lat (stab x : Subgroup T)) ≤ 2 :=
  rank_le _ 2 a.succAbove fun g hg h => eq_one fun c => by
    rcases Fin.eq_self_or_eq_succAbove a c with rfl | ⟨k, rfl⟩
    · exact (stab_iff x g).mp hg _ ha
    · exact h k

theorem rank_le_one {x : S} {a b : Fin 3} (hab : a ≠ b) (ha : x.1 a ≠ 0) (hb : x.1 b ≠ 0) : finrank ℤ (lat (stab x : Subgroup T)) ≤ 1 := by
  have key : ∀ a b : Fin 3, a ≠ b → ∃ c, ∀ d, d = a ∨ d = b ∨ d = c := by decide
  obtain ⟨c, hc⟩ := key a b hab
  refine rank_le _ 1 (fun _ => c) fun g hg h => eq_one fun d => ?_
  rcases hc d with rfl | rfl | rfl
  · exact (stab_iff x g).mp hg _ ha
  · exact (stab_iff x g).mp hg _ hb
  · exact h 0

/-- `x` has exactly one nonzero component, `a` -/
def Only (x : S) (a : Fin 3) : Prop := x.1 a ≠ 0 ∧ ∀ b, b ≠ a → x.1 b = 0

theorem only_stab {x : S} {a : Fin 3} (h : Only x a) (g : T) : tr g • x = x ↔ cd a g = 0 := by
  rw [stab_iff]
  constructor
  · exact fun h1 => h1 a h.1
  · intro h1 b hb
    by_cases hba : b = a
    · rw [hba]; exact h1
    · exact absurd (h.2 b hba) hb

theorem two_le_rank {x : S} {a : Fin 3} (h : ∀ b, b ≠ a → x.1 b = 0) : 2 ≤ finrank ℤ (lat (stab x : Subgroup T)) := by
  refine le_rank _ 2 (AddMonoidHom.mk' (fun v => Fin.insertNth (α := fun _ => ℤ) a 0 v) (fun v v' => ?_)) (fun v v' hv => ?_) (fun v => ?_)
  · funext c
    rcases Fin.eq_self_or_eq_succAbove a c with rfl | ⟨k, rfl⟩
    · rw [Pi.add_apply, Fin.insertNth_apply_same, Fin.insertNth_apply_same, Fin.insertNth_apply_same, add_zero]
    · rw [Pi.add_apply, Fin.insertNth_apply_succAbove, Fin.insertNth_apply_succAbove, Fin.insertNth_apply_succAbove]; rfl
  · funext k
    have h1 := congrFun hv (a.succAbove k)
    change Fin.insertNth (α := fun _ => ℤ) a 0 v (a.succAbove k) = Fin.insertNth (α := fun _ => ℤ) a 0 v' (a.succAbove k) at h1
    rwa [Fin.insertNth_apply_succAbove, Fin.insertNth_apply_succAbove] at h1
  · refine (stab_iff x _).mpr fun b hb => ?_
    have hba : b = a := by_contra fun hne => hb (h b hne)
    subst hba
    exact Fin.insertNth_apply_same (α := fun _ => ℤ) b 0 v

theorem three_le_rank : 3 ≤ finrank ℤ (lat (stab (0 : S) : Subgroup T)) :=
  le_rank _ 3 (AddMonoidHom.id _) Function.injective_id fun _ => (stab_iff 0 _).mpr fun _ ha => absurd rfl ha

end Neg
