import Ex1
/-! Non-vacuity, part 2: layers of 2D toric codes as a planon-modular p-theory in the sense of `Defs.lean` -/
open PC4933 Module
noncomputable section
namespace Ex

/-- the module of sectors of a stack of layers with two types of particles `e`, `m` that are exchanged by `x` and by `y`: `ℤ₂[G]`, `G = ℤ₂ × ℤ` -/
abbrev G := ZMod 2 × ℤ
/-- the action of translations on the labels -/
def kap (g : T) : G := (((cd 0 g + cd 1 g : ℤ) : ZMod 2), cd 2 g)
theorem kap_mul (g h : T) : kap (g * h) = kap g + kap h := by
  refine Prod.ext ?_ rfl
  change (((cd 0 (g * h) + cd 1 (g * h) : ℤ) : ZMod 2)) = ((cd 0 g + cd 1 g : ℤ) : ZMod 2) + ((cd 0 h + cd 1 h : ℤ) : ZMod 2)
  rw [cd_mul, cd_mul, ← Int.cast_add]; congr 1; ring
def kapHom : Additive T →+ G := AddMonoidHom.mk' (fun g => kap g.toMul) (fun _ _ => kap_mul _ _)
theorem kap_zpow (g : T) (i : ℤ) : kap (g ^ i) = i • kap g := map_zsmul kapHom i (Additive.ofMul g)
theorem kap_pow (g : T) (i : ℕ) : kap (g ^ i) = i • kap g := map_nsmul kapHom i (Additive.ofMul g)

/-- exchange of `e` and `m` -/
def u : G := (1, 0)
theorem u_u : u + u = 0 := by decide

abbrev F2 := ZMod 2

/-- the braiding: `e` with `m` in the same layer -/
def bet : (G →₀ F2) →+ (G →₀ F2) →+ F2 := Finsupp.liftAddHom fun c => AddMonoidHom.mk' (fun a => AddMonoidHom.mk' (fun f => a * f (c + u))
  (fun f g => by rw [← mul_add]; rfl)) (fun a b => AddMonoidHom.ext fun f => add_mul _ _ _)
theorem bet_single (c : G) (a : F2) (f : G →₀ F2) : bet (Finsupp.single c a) f = a * f (c + u) := by
  unfold bet; rw [Finsupp.liftAddHom_apply_single]; rfl

theorem bet_symm (f g : G →₀ F2) : bet f g = bet g f := by
  classical
  induction f using Finsupp.induction_linear with
  | zero => rw [map_zero, map_zero]; rfl
  | add f f' h h' => rw [bet.map_add, (bet g).map_add, ← h, ← h']; rfl
  | single c a =>
    induction g using Finsupp.induction_linear with
    | zero => rw [map_zero, map_zero]; rfl
    | add f f' h h' => rw [bet.map_add, (bet _).map_add, h, h']; rfl
    | single d b =>
      rw [bet_single, bet_single, Finsupp.single_apply, Finsupp.single_apply]
      have h1 : c + u = d ↔ d + u = c := by
        constructor
        · rintro rfl; rw [add_assoc, u_u, add_zero]
        · rintro rfl; rw [add_assoc, u_u, add_zero]
      by_cases h : c + u = d
      · rw [ite_eq_left h, ite_eq_left (h1.mp h), mul_comm]
      · rw [ite_eq_right h, ite_eq_right (fun h' => h (h1.mpr h')), mul_zero, mul_zero]

variable {S : Type} [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]

/-- `S ≅ ℤ₂[G]` as a module over the translations -/
structure Layers (S : Type) [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] where
  q : S →+ (G →₀ F2)
  inj : Function.Injective q
  q_tr : ∀ (g : T) (x : S) (c : G), q (tr g • x) (kap g + c) = q x c
  e₀ : S
  q_e₀ : q e₀ = Finsupp.single 0 1

namespace Layers
variable (D : Layers S)

theorem q_tr' (g : T) (x : S) (c : G) : D.q (tr g • x) c = D.q x (- kap g + c) := by
  rw [← D.q_tr g x (- kap g + c), add_neg_cancel_left]

include D in
theorem two (x : S) : 2 • x = 0 := D.inj (by
  rw [map_nsmul, map_zero]
  refine Finsupp.ext fun c => ?_
  change 2 • (D.q x c) = 0
  rw [two_nsmul]; exact CharTwo.add_self_eq_zero _)

include D in
/-- a nonzero sector is fixed only by translations in the layer -/
theorem stab_le {x : S} (hx : x ≠ 0) {g : T} (hg : tr g • x = x) : cd 2 g = 0 := by
  by_contra hne
  apply hx
  apply D.inj
  rw [map_zero]
  refine periodic_zero _ (kap g + ·) (fun c n m hnm => ?_) (fun c => ?_)
  · have it : ∀ n : ℕ, (kap g + ·)^[n] c = n • kap g + c := fun n => by
      induction n with
      | zero => rw [zero_smul, zero_add]; rfl
      | succ n ih => rw [Function.iterate_succ_apply', ih, succ_nsmul']; abel
    have h1 := congrArg Prod.snd (show n • kap g + c = m • kap g + c from (it n).symm.trans (hnm.trans (it m)))
    have h2 : (n : ℤ) * cd 2 g + c.2 = (m : ℤ) * cd 2 g + c.2 := by
      rw [← nsmul_eq_mul, ← nsmul_eq_mul]; exact h1
    exact_mod_cast mul_right_cancel₀ hne (add_right_cancel h2)
  · conv_rhs => rw [← D.q_tr g, hg]

include D in
/-- squares of translations in the layer fix everything -/
theorem fix (x : S) {g : T} (hg : cd 2 g = 0) : tr (g ^ 2) • x = x := by
  apply D.inj
  refine Finsupp.ext fun c => ?_
  rw [D.q_tr']
  have : kap (g ^ 2) = 0 := by
    rw [kap_pow]
    refine Prod.ext ?_ ?_
    · change 2 • (((cd 0 g + cd 1 g : ℤ) : ZMod 2)) = 0
      rw [two_nsmul]; exact CharTwo.add_self_eq_zero _
    · change 2 • cd 2 g = 0
      rw [hg]; rfl
  rw [this, neg_zero, zero_add]

theorem gen (f : G →₀ F2) : ∃ y ∈ Submodule.span (MonoidAlgebra ℤ T) {D.e₀}, D.q y = f := by
  induction f using Finsupp.induction_linear with
  | zero => exact ⟨0, Submodule.zero_mem _, map_zero _⟩
  | add f g hf hg =>
    obtain ⟨y, hy, rfl⟩ := hf
    obtain ⟨z, hz, rfl⟩ := hg
    exact ⟨y + z, Submodule.add_mem _ hy hz, map_add _ _ _⟩
  | single c a =>
    have hc : kap (tl c.1.val 0 c.2) = c := by
      refine Prod.ext ?_ rfl
      change (((c.1.val : ℤ) + 0 : ℤ) : ZMod 2) = c.1
      rw [add_zero, Int.cast_natCast, ZMod.natCast_zmod_val]
    refine ⟨a.val • tr (tl c.1.val 0 c.2) • D.e₀, Submodule.smul_of_tower_mem _ _ (Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self _)), ?_⟩
    classical
    rw [map_nsmul]
    refine Finsupp.ext fun d => ?_
    change a.val • (D.q (tr _ • D.e₀) d) = _
    rw [D.q_tr', D.q_e₀, hc, Finsupp.single_apply, Finsupp.single_apply]
    by_cases h : d = c
    · rw [ite_eq_left h, ite_eq_left (by rw [h, neg_add_cancel]), nsmul_eq_mul, mul_one, ZMod.natCast_zmod_val]
    · rw [ite_eq_right h, ite_eq_right (fun h' => h (by rw [← add_neg_cancel_left c d, h', add_zero])), smul_zero]

include D in
theorem fg : Module.Finite (MonoidAlgebra ℤ T) S := by
  refine ⟨⟨{D.e₀}, ?_⟩⟩
  rw [Finset.coe_singleton, eq_top_iff]
  intro x _
  obtain ⟨y, hy, h⟩ := D.gen (D.q x)
  rw [← D.inj h]; exact hy

/-- the coordinates in the layer -/
def pr : Additive T →ₗ[ℤ] (Fin 2 → ℤ) := (AddMonoidHom.mk' (fun g k => cd k.castSucc g.toMul) (fun _ _ => rfl)).toIntLinearMap

include D in
theorem finrank_le {x : S} (hx : x ≠ 0) : finrank ℤ (lat (stab x : Subgroup T)) ≤ 2 := by
  have h := LinearMap.finrank_le_finrank_of_injective (f := pr ∘ₗ (lat (stab x : Subgroup T)).subtype) (by
    intro g h hgh
    apply Subtype.ext
    have h0 := congrFun hgh 0
    have h1 := congrFun hgh 1
    refine T_ext (g := g.1.toMul) (h := h.1.toMul) h0 h1 ?_
    rw [D.stab_le hx (g := g.1.toMul) g.2, D.stab_le hx (g := h.1.toMul) h.2])
  rwa [finrank_fin_fun] at h

include D in
theorem le_finrank (x : S) : 2 ≤ finrank ℤ (lat (stab x : Subgroup T)) := by
  have : Module.Finite ℤ (Additive T) := Module.Finite.of_basis bT
  let i : (Fin 2 → ℤ) →ₗ[ℤ] lat (stab x : Subgroup T) := (AddMonoidHom.mk' (fun v => ⟨Additive.ofMul ((tl (v 0) (v 1) 0) ^ 2), D.fix x rfl⟩) (fun v w => by
    apply Subtype.ext
    refine T_ext ?_ ?_ ?_
    · change cd 0 (tl (v 0 + w 0) (v 1 + w 1) 0 ^ 2) = cd 0 (tl (v 0) (v 1) 0 ^ 2 * tl (w 0) (w 1) 0 ^ 2)
      rw [cd_mul, cd_pow, cd_pow, cd_pow]; simp; ring
    · change cd 1 (tl (v 0 + w 0) (v 1 + w 1) 0 ^ 2) = cd 1 (tl (v 0) (v 1) 0 ^ 2 * tl (w 0) (w 1) 0 ^ 2)
      rw [cd_mul, cd_pow, cd_pow, cd_pow]; simp; ring
    · change cd 2 (tl (v 0 + w 0) (v 1 + w 1) 0 ^ 2) = cd 2 (tl (v 0) (v 1) 0 ^ 2 * tl (w 0) (w 1) 0 ^ 2)
      rw [cd_mul, cd_pow, cd_pow, cd_pow]; simp)).toIntLinearMap
  have h := LinearMap.finrank_le_finrank_of_injective (f := i) (by
    intro v w h
    have h0 : cd 0 (tl (v 0) (v 1) 0 ^ 2) = cd 0 (tl (w 0) (w 1) 0 ^ 2) := congrArg (fun g : lat (stab x : Subgroup T) => cd 0 g.1.toMul) h
    have h1 : cd 1 (tl (v 0) (v 1) 0 ^ 2) = cd 1 (tl (w 0) (w 1) 0 ^ 2) := congrArg (fun g : lat (stab x : Subgroup T) => cd 1 g.1.toMul) h
    rw [cd_pow, cd_pow] at h0 h1
    simp at h0 h1
    funext k; fin_cases k
    · exact h0
    · exact h1)
  rwa [finrank_fin_fun] at h

/-- the fusion theory -/
def fusion : FusionTheory T S where
  basis := bT
  fg := D.fg
  finite_order x := ⟨2, two_pos, D.two x⟩
  no_fully_mobile x h := by
    obtain ⟨e⟩ := h
    by_contra hx
    have h1 := D.finrank_le hx
    rw [finrank_lat e] at h1
    omega
  η := etaT
  η_basis := etaT_basis

/-- every nonzero sector is a planon -/
theorem isPlanon {x : S} (hx : x ≠ 0) : D.fusion.IsPlanon x := by
  have : Module.Finite ℤ (Additive T) := Module.Finite.of_basis bT
  have : Module.Free ℤ (Additive T) := Module.Free.of_basis bT
  exact equiv_of_finrank_lat (le_antisymm (D.finrank_le hx) (D.le_finrank x))

/-- the braiding of sectors -/
def B : S →+ S →+ F2 := AddMonoidHom.mk' (fun p => (bet (D.q p)).comp D.q) (fun p p' => by rw [map_add, map_add]; rfl)
theorem B_apply (p x : S) : D.B p x = bet (D.q p) (D.q x) := rfl

theorem B_inv (g : T) (p x : S) : D.B (tr g • p) (tr g • x) = D.B p x := by
  rw [B_apply, B_apply]
  have key : ∀ (f f' : G →₀ F2) (h h' : G →₀ F2) (w : G), (∀ c, f' (w + c) = f c) → (∀ c, h' (w + c) = h c) → bet f' h' = bet f h := by
    intro f f' h h' w hf hh
    have hf' : f' = Finsupp.mapDomain (w + ·) f := by
      refine Finsupp.ext fun c => ?_
      have h1 := hf (-w + c)
      rw [add_neg_cancel_left] at h1
      rw [h1]
      have h2 := Finsupp.mapDomain_apply_of_injective (add_right_injective w) f (-w + c)
      rw [add_neg_cancel_left] at h2
      exact h2.symm
    subst hf'
    clear hf
    induction f using Finsupp.induction_linear with
    | zero => rw [Finsupp.mapDomain_zero, map_zero]; rfl
    | add f f' h h' => rw [Finsupp.mapDomain_add, bet.map_add, bet.map_add]; exact congrArg₂ (· + ·) h h'
    | single c a => rw [Finsupp.mapDomain_single, bet_single, bet_single, add_assoc, hh]
  exact key _ _ _ _ (kap g) (D.q_tr g p) (D.q_tr g x)

theorem B_local {g : T} (hg : cd 2 g ≠ 0) (p x : S) : ∃ m : ℕ, ∀ i : ℤ, (m : ℤ) ≤ |i| → D.B (tr (g ^ i) • p) x = 0 := by
  -- it is enough to show that this holds for all but finitely many `i`
  have hfin : ∀ f h : G →₀ F2, {i : ℤ | bet (Finsupp.mapDomain (kap (g ^ i) + ·) f) h ≠ 0}.Finite := by
    intro f h
    induction f using Finsupp.induction_linear with
    | zero =>
      refine Set.finite_empty.subset fun i hi => hi ?_
      rw [Finsupp.mapDomain_zero, map_zero]; rfl
    | add f f' h1 h2 =>
      refine (h1.union h2).subset fun i hi => ?_
      by_contra hne
      simp only [Set.mem_union, Set.mem_ofPred_eq, not_or, not_not] at hne
      apply hi
      rw [Finsupp.mapDomain_add, bet.map_add]
      exact (congrArg₂ (· + ·) hne.1 hne.2).trans (add_zero _)
    | single c a =>
      refine ((h.support.finite_toSet.preimage (f := fun i : ℤ => kap (g ^ i) + c + u) ?_)).subset fun i hi => ?_
      · intro i _ j _ hij
        have h1 := congrArg Prod.snd (add_right_cancel (add_right_cancel hij))
        rw [kap_zpow, kap_zpow] at h1
        have h2 : i * cd 2 g = j * cd 2 g := by rw [← smul_eq_mul, ← smul_eq_mul]; exact h1
        exact mul_right_cancel₀ hg h2
      · rw [Set.mem_preimage, Finset.mem_coe, Finsupp.mem_support_iff]
        intro h0
        apply hi
        rw [Finsupp.mapDomain_single, bet_single, h0, mul_zero]
  have hq : ∀ i : ℤ, D.q (tr (g ^ i) • p) = Finsupp.mapDomain (kap (g ^ i) + ·) (D.q p) := by
    intro i
    refine Finsupp.ext fun c => ?_
    rw [D.q_tr']
    have h2 := Finsupp.mapDomain_apply_of_injective (add_right_injective (kap (g ^ i))) (D.q p) (- kap (g ^ i) + c)
    rw [add_neg_cancel_left] at h2
    exact h2.symm
  obtain ⟨M, hM⟩ := (hfin (D.q p) (D.q x)).bddAbove
  obtain ⟨M', hM'⟩ := (hfin (D.q p) (D.q x)).bddBelow
  refine ⟨(|M| + |M'| + 1).toNat, fun i hi => ?_⟩
  by_contra hne
  have h1 : i ∈ {i : ℤ | bet (Finsupp.mapDomain (kap (g ^ i) + ·) (D.q p)) (D.q x) ≠ 0} := by
    change bet _ _ ≠ 0
    rw [← hq]; exact hne
  have h2 := hM h1
  have h3 := hM' h1
  have h4 := le_abs_self M
  have h5 := neg_abs_le M'
  have h6 := abs_nonneg M
  have h7 := abs_nonneg M'
  rcases abs_cases i with h8 | h8 <;> omega

/-- the p-theory -/
def pTheory : PTheory T S where
  toFusionTheory := D.fusion
  n := 2
  n_pos := two_pos
  n_smul := D.two
  pair a := D.B.comp (D.fusion.planonModule a).subtype.toAddMonoidHom
  pair_symm a p p' := bet_symm _ _
  pair_inv a g p x := D.B_inv g p x
  pair_local a p x g h := by
    refine D.B_local (fun h0 => ?_) p x
    have := h 2 (Subtype.ext (by
      change tr (g ^ (2 : ℤ)) • (p : S) = p
      exact D.fix (p : S) h0))
    omega

theorem planonModular : D.pTheory.PlanonModular := by
  intro x hx
  have hq : D.q x ≠ 0 := fun h => hx (D.inj (by rw [h, map_zero]))
  obtain ⟨c, hc⟩ := Finsupp.ne_iff.mp hq
  obtain ⟨p, -, hp⟩ := D.gen (Finsupp.single (c + u) 1)
  have hB : D.B p x ≠ 0 := by
    rw [B_apply, hp, bet_single, add_assoc, u_u, add_zero, one_mul]; exact hc
  have hp0 : p ≠ 0 := by
    rintro rfl
    apply hB; rw [map_zero]; rfl
  let a : D.pTheory.Orientation := ⟨D.fusion.orientation p, p, D.isPlanon hp0, rfl⟩
  exact ⟨a, ⟨p, Submodule.subset_span ⟨D.isPlanon hp0, rfl⟩⟩, hB⟩

theorem nontrivial : D.e₀ ≠ 0 := by
  intro h
  have h1 := D.q_e₀
  rw [h, map_zero] at h1
  have h2 := DFunLike.congr_fun h1 0
  rw [Finsupp.single_eq_same] at h2
  exact absurd h2.symm one_ne_zero

end Layers
end Ex
