import D_example

/-!
Referee R11, file E.
1. Negative control: the fracton sector of the X-cube model alone, `S = {f ∈ L³ : aug f_0 = aug f_1 = aug f_2}` with the coefficient pairing, is a
   planon-modular `PTheory`, but `C ≇ W₁` (`|C| = n²`, `|W₁| = n`).  So the hypothesis `S ≅ S^⋆` cannot be dropped, and `C`, `W₁` are not
   the same thing by some accident of the definitions.
2. The stack of 2D toric codes, `S = L²`, pairing `e`-`m`: all hypotheses hold, `C = W₁ = 0`.
-/

open Module PC4933

noncomputable section

namespace R11.Ex

section Negative
variable (n : ℕ)

/-- the diagonal of `ℤ_n³` -/
def VD : AddSubgroup (Fin 3 → ZMod n) where
  carrier := {c | ∀ i j, c i = c j}
  zero_mem' := fun _ _ => rfl
  add_mem' := fun {c d} hc hd i j => by rw [Pi.add_apply, Pi.add_apply, hc i j, hd i j]
  neg_mem' := fun {c} hc i j => by rw [Pi.neg_apply, Pi.neg_apply, hc i j]

theorem VD_ax (c : Fin 3 → ZMod n) (hc : c ∈ VD n) (k : Fin 3) (h : ∀ j, (id j : Fin 3) ≠ k → c j = 0) : c = 0 := by
  obtain ⟨j, hj⟩ : ∃ j : Fin 3, j ≠ k := by clear h; revert k; decide
  funext i
  rw [hc i j]; exact h j hj

def VD_equiv : VD n ≃+ ZMod n where
  toFun c := c.1 0
  invFun u := ⟨fun _ => u, fun _ _ => rfl⟩
  left_inv c := Subtype.ext (funext fun i => c.2 0 i)
  right_inv _ := rfl
  map_add' _ _ := rfl

variable [NeZero n]

/-- the fracton sector alone -/
def frac3 : PTheory T3 (SV n id (VD n)) := pth n id (VD n) id (fun _ => rfl) (fun _ => rfl)

theorem frac3_modular : (frac3 n).PlanonModular := pth_modular n id (VD n) id (fun _ => rfl) (fun _ => rfl)

variable (hn : 2 ≤ n)

include hn in
omit [NeZero n] in
theorem dd_ne_zero (i : ℤ) : dd n i ≠ 0 := by
  intro h
  have h1 := σ_dd n (Finsupp.single i 1) i
  rw [h, map_zero, Finsupp.single_eq_same] at h1
  have : Fact (1 < n) := ⟨by omega⟩
  exact zero_ne_one h1

/-- the orientation `v_k = 0` -/
def ori (k : Fin 3) : (frac3 n).Orientation :=
  ⟨pl k, one n id (VD n) k (dd n 0) (aug_dd n 0),
    planon_of n id (VD n) (k := k) (fun h => dd_ne_zero n hn 0 (by rw [← one_same n id (VD n) k (dd n 0) (aug_dd n 0), h]; rfl))
      (fun j hj => one_ne n id (VD n) hj _ _)⟩

theorem ori_injective : Function.Injective (ori n hn) := by
  intro k k' h
  have h1 : pl k = pl k' := congrArg Subtype.val h
  by_contra hne
  have h2 : (Pi.single k' 1 : Fin 3 → ℝ) ∈ pl k := by rw [mem_pl]; exact Pi.single_eq_of_ne hne _
  rw [h1, mem_pl, Pi.single_eq_same] at h2
  exact one_ne_zero h2

/-- `K_a` consists of the sectors whose component `k` vanishes, if `a` is the plane `v_k = 0` -/
theorem comp_of_K (k : Fin 3) {x : SV n id (VD n)} (hx : x ∈ (frac3 n).K (ori n hn k)) : x.1 k = 0 := by
  by_contra hj
  obtain ⟨i, hi⟩ := Finsupp.ne_iff.mp hj
  obtain ⟨i', hi'⟩ := Infinite.exists_notMem_finset (x.1 k).support
  have hi'' : x.1 k i' = 0 := Finsupp.notMem_support_iff.mp hi'
  have haug : aug n (Finsupp.single i 1 - Finsupp.single i' 1) = 0 := by rw [map_sub, aug_single, aug_single, sub_self]
  have hval : cdot n (Finsupp.single i 1 - Finsupp.single i' 1) (x.1 k) = x.1 k i := by
    rw [map_sub, AddMonoidHom.sub_apply, cdot_single, cdot_single, hi'', one_mul, mul_zero, sub_zero]
  have h0 : (Finsupp.single i 1 - Finsupp.single i' 1 : L n) ≠ 0 := by
    intro h; rw [h, map_zero, AddMonoidHom.zero_apply] at hval; exact hi hval.symm
  have h1 := planon_of n id (VD n) (x := one n id (VD n) k _ haug) (k := k)
    (fun h => h0 (by rw [← one_same n id (VD n) k _ haug, h]; rfl)) (fun j hj => one_ne n id (VD n) hj _ _)
  have h2 : dot n id (VD n) id (one n id (VD n) k _ haug) x = 0 := hx ⟨_, Submodule.subset_span ⟨h1.1, h1.2⟩⟩
  rw [dot_apply, Finset.sum_eq_single k] at h2
  · rw [one_same] at h2
    exact hi (hval.symm.trans h2)
  · intro j' _ hj'; rw [one_ne n id (VD n) hj', map_zero, AddMonoidHom.zero_apply]
  · intro h; exact absurd (Finset.mem_univ _) h

/-- the total charge of the component `k`, as a function of the plane charge -/
def κ₁ (k : Fin 3) : (SV n id (VD n) ⧸ (frac3 n).K (ori n hn k)) →+ ZMod n :=
  QuotientAddGroup.lift ((frac3 n).K (ori n hn k)).toAddSubgroup
    (AddMonoidHom.mk' (fun x => aug n (x.1 k)) (fun x y => map_add (aug n) (x.1 k) (y.1 k)))
    (fun x hx => by change aug n (x.1 k) = 0; rw [comp_of_K n hn k hx, map_zero])

/-- the three total charges of an element of `Q`, modulo the diagonal -/
def κ₂ : (frac3 n).Q →+ (Fin 3 → ZMod n) ⧸ VD n :=
  (QuotientAddGroup.mk' (VD n)).comp (AddMonoidHom.mk' (fun q k => κ₁ n hn k (q (ori n hn k))) (fun _ _ => funext fun _ => map_add _ _ _))

def κ : (frac3 n).C →+ (Fin 3 → ZMod n) ⧸ VD n :=
  QuotientAddGroup.lift (LinearMap.range (frac3 n).π).toAddSubgroup (κ₂ n hn) (by
    rintro _ ⟨x, rfl⟩
    exact (QuotientAddGroup.eq_zero_iff _).mpr x.2)

theorem κ_surjective : Function.Surjective (κ n hn) := by
  classical
  intro z
  obtain ⟨c, rfl⟩ := QuotientAddGroup.mk_surjective z
  let u : ZMod n → SV n id (VD n) := fun e => ⟨fun _ => Finsupp.single 0 e, by intro i j; rfl⟩
  let q : (frac3 n).Q := fun a => if h : ∃ k, ori n hn k = a then ((frac3 n).K a).mkQ (u (c h.choose)) else 0
  refine ⟨(LinearMap.range (frac3 n).π).mkQ q, ?_⟩
  change κ₂ n hn q = _
  refine congrArg (QuotientAddGroup.mk' (VD n)) (funext fun k => ?_)
  have h : ∃ k', ori n hn k' = ori n hn k := ⟨k, rfl⟩
  have h1 : q (ori n hn k) = ((frac3 n).K (ori n hn k)).mkQ (u (c h.choose)) := dite_eq_left h
  change κ₁ n hn k (q (ori n hn k)) = c k
  rw [h1, ori_injective n hn h.choose_spec]
  exact aug_single n 0 (c k)

include hn in
/-- **Negative control**: a planon-modular p-theory with `C ≇ W₁`; consequently `S ≇ S^⋆` along every transverse `t` -/
theorem negative_control : (frac3 n).PlanonModular ∧ ¬ Nonempty ((frac3 n).C ≃+ (frac3 n).W₁) ∧
    ∀ t : T3, (∀ a : (frac3 n).Orientation, (frac3 n).η (Additive.ofMul t) ∉ a.1) →
      ¬ ∃ Φ : SV n id (VD n) ≃+ localDual (SV n id (VD n)) t, ∀ (g : T3) (x y : SV n id (VD n)), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y) := by
  have key : ¬ Nonempty ((frac3 n).C ≃+ (frac3 n).W₁) := by
    rintro ⟨e⟩
    let e' : (frac3 n).C ≃+ ZMod n := (e.trans (W₁_equiv n id (VD n) (VD_ax n))).trans (VD_equiv n)
    have : Finite (frac3 n).C := Finite.of_equiv _ e'.symm.toEquiv
    have h1 : Nat.card (frac3 n).C = n := by rw [Nat.card_congr e'.toEquiv, Nat.card_zmod]
    have h2 : Nat.card ((Fin 3 → ZMod n) ⧸ VD n) ≤ n := (Nat.card_le_card_of_surjective (κ n hn) (κ_surjective n hn)).trans h1.le
    have h3 := (VD n).card_eq_card_quotient_mul_card_addSubgroup
    rw [Nat.card_congr (VD_equiv n).toEquiv, Nat.card_zmod, Nat.card_fun, Nat.card_zmod, Nat.card_eq_fintype_card, Fintype.card_fin] at h3
    have h4 : n ^ 3 ≤ n * n := h3 ▸ Nat.mul_le_mul_right n h2
    have h5 : n * n < n ^ 3 := by
      have : 0 < n * n := Nat.mul_pos (by omega) (by omega)
      calc n * n < n * n * n := by nlinarith
        _ = n ^ 3 := by ring
    omega
  refine ⟨frac3_modular n, key, fun t ht ⟨Φ, hΦ⟩ => ?_⟩
  exact key ((frac3 n).constraint_group_dual (frac3_modular n) t ht Φ hΦ).2.2.2.2

end Negative

section Toric
variable (n : ℕ) [NeZero n]

/-- both components (`e` and `m`) move with the `z`-coordinate -/
def ιT : Fin 2 → Fin 3 := fun _ => 2

/-- the stack of `ℤ_n` toric codes: `S = ℤ_n[ℤ]²`, `⟨(e,m), (e',m')⟩ = Σ_i e_i m'_i + m_i e'_i` -/
def toric : PTheory T3 (SV n ιT ⊤) := pth n ιT ⊤ Fin.rev Fin.rev_rev (fun _ => rfl)

theorem toric_modular : (toric n).PlanonModular := pth_modular n ιT ⊤ Fin.rev Fin.rev_rev (fun _ => rfl)

omit [NeZero n] in
/-- it really is all of `L²` -/
theorem toric_all (f : M n ιT) : f ∈ SV n ιT ⊤ := trivial

/-- one anyon of type `j` in the layer `i` -/
def anyon (j : Fin 2) (i : ℤ) : SV n ιT ⊤ := ⟨inj n ιT j (Finsupp.single i 1), trivial⟩

omit [NeZero n] in
theorem dot_anyon (x : SV n ιT ⊤) (j : Fin 2) (i : ℤ) : dot n ιT ⊤ Fin.rev x (anyon n j.rev i) = x.1 j i := by
  rw [dot_apply, Finset.sum_eq_single j]
  · change cdot n (x.1 j) (inj n ιT j.rev (Finsupp.single i 1) j.rev) = _
    rw [inj_same, cdot_comm, cdot_single, one_mul]
  · intro j' _ hj'
    change cdot n (x.1 j') (inj n ιT j.rev (Finsupp.single i 1) j'.rev) = 0
    rw [inj_ne n ιT (fun h => hj' (Fin.rev_injective h)), map_zero]
  · intro h; exact absurd (Finset.mem_univ _) h

omit [NeZero n] in
theorem dot_local (x y : SV n ιT ⊤) : {k : ℤ | dot n ιT ⊤ Fin.rev x (tr (tt ^ k) • y) ≠ 0}.Finite := by
  choose N hN using fun j : Fin 2 => cdot_local n (y.1 j.rev) (x.1 j)
  refine (Set.finite_Icc (-((∑ j, N j : ℕ) : ℤ)) ((∑ j, N j : ℕ) : ℤ)).subset ?_
  intro k hk
  by_contra hout
  apply hk
  have hNj : ∀ j, (N j : ℤ) ≤ (∑ j, N j : ℕ) := fun j => by
    exact_mod_cast Finset.single_le_sum (f := N) (fun _ _ => Nat.zero_le _) (Finset.mem_univ j)
  rw [dot_apply]
  refine Finset.sum_eq_zero fun j _ => ?_
  rw [tr_val, tt_zpow, cdot_comm]
  refine hN j k ?_
  have h1 := hNj j
  rw [Set.mem_Icc, not_and_or, not_le, not_le] at hout
  rcases hout with h | h
  · rw [abs_of_neg (by omega)]; omega
  · rw [abs_of_nonneg (by omega)]; omega

/-- `x ↦ ⟨x, ·⟩` as a map to `S^⋆` -/
def ΦT : SV n ιT ⊤ →+ localDual (SV n ιT ⊤) tt :=
  AddMonoidHom.mk' (fun x => ⟨(frac n).comp (dot n ιT ⊤ Fin.rev x), fun y => (dot_local n x y).subset fun k hk h => hk (by
      rw [AddMonoidHom.comp_apply, h, map_zero])⟩)
    (fun x y => Subtype.ext (AddMonoidHom.ext fun z => by
      change frac n (dot n ιT ⊤ Fin.rev (x + y) z) = frac n (dot n ιT ⊤ Fin.rev x z) + frac n (dot n ιT ⊤ Fin.rev y z)
      rw [map_add, AddMonoidHom.add_apply, map_add]))

theorem ΦT_bijective : Function.Bijective (ΦT n) := by
  constructor
  · rw [injective_iff_map_eq_zero]
    intro x hx
    refine SV_ext n ιT ⊤ fun j => Finsupp.ext fun i => ?_
    have h1 : frac n (dot n ιT ⊤ Fin.rev x (anyon n j.rev i)) = 0 := DFunLike.congr_fun (congrArg Subtype.val hx) (anyon n j.rev i)
    rw [dot_anyon] at h1
    exact (injective_iff_map_eq_zero _).mp (frac_injective n) _ h1
  · rintro ⟨φ, hφ⟩
    choose φ' hφ' using fun y => exists_frac n (φ y) (by rw [← map_nsmul, n_smul_eq, map_zero])
    have htr : ∀ (k : ℤ) (j : Fin 2), tr (tt ^ k) • anyon n j 0 = anyon n j k := fun k j => by
      refine Subtype.ext ?_
      change (tr (tt ^ k) • inj n ιT j (Finsupp.single 0 1) : M n ιT) = inj n ιT j (Finsupp.single k 1)
      rw [tr_inj, tt_zpow, sh_single, zero_add]
    have hfin : ∀ j : Fin 2, {i : ℤ | φ' (anyon n j.rev i) ≠ 0}.Finite := fun j => by
      refine (hφ (anyon n j.rev 0)).subset fun i hi h => hi ?_
      rw [htr, ← hφ'] at h
      exact (injective_iff_map_eq_zero _).mp (frac_injective n) _ h
    let x : SV n ιT ⊤ := ⟨fun j => Finsupp.ofSupportFinite (fun i => φ' (anyon n j.rev i)) (hfin j), trivial⟩
    refine ⟨x, Subtype.ext ?_⟩
    change (frac n).comp (dot n ιT ⊤ Fin.rev x) = φ
    -- compare on the anyons, which generate `S`
    have h1 : ((frac n).comp (dot n ιT ⊤ Fin.rev x)).comp (AddMonoidHom.mk' (fun f : M n ιT => (⟨f, trivial⟩ : SV n ιT ⊤)) (fun _ _ => rfl)) =
        φ.comp (AddMonoidHom.mk' (fun f : M n ιT => (⟨f, trivial⟩ : SV n ιT ⊤)) (fun _ _ => rfl)) := by
      refine hom_ext n ιT fun j i c => ?_
      have h2 : (⟨inj n ιT j (Finsupp.single i c), trivial⟩ : SV n ιT ⊤) = c.val • anyon n j.rev.rev i := by
        refine Subtype.ext ?_
        change inj n ιT j (Finsupp.single i c) = c.val • inj n ιT j.rev.rev (Finsupp.single i 1)
        rw [Fin.rev_rev, ← map_nsmul, Finsupp.smul_single, nsmul_eq_mul, mul_one, ZMod.natCast_zmod_val]
      change frac n (dot n ιT ⊤ Fin.rev x ⟨inj n ιT j (Finsupp.single i c), trivial⟩) = φ ⟨inj n ιT j (Finsupp.single i c), trivial⟩
      rw [h2, map_nsmul, map_nsmul, map_nsmul, dot_anyon]
      congr 1
      exact hφ' _
    exact AddMonoidHom.ext fun y => DFunLike.congr_fun h1 y.1

/-- **Toric code layers**: all hypotheses hold, and `C = W₁ = 0`, as in [W, Table III] -/
theorem toric_satisfies_all : (toric n).PlanonModular ∧
    ∃ t : T3, (∀ a : (toric n).Orientation, (toric n).η (Additive.ofMul t) ∉ a.1) ∧
      ∃ Φ : SV n ιT ⊤ ≃+ localDual (SV n ιT ⊤) t, (∀ (g : T3) (x y : SV n ιT ⊤), (Φ (tr g • x)).1 y = (Φ x).1 (tr g⁻¹ • y)) ∧
        Subsingleton (toric n).W₁ ∧ Subsingleton (toric n).C := by
  have hΦ : ∀ (g : T3) (x y : SV n ιT ⊤), (AddEquiv.ofBijective (ΦT n) (ΦT_bijective n) (tr g • x)).1 y =
      (AddEquiv.ofBijective (ΦT n) (ΦT_bijective n) x).1 (tr g⁻¹ • y) := by
    intro g x y
    change frac n (dot n ιT ⊤ Fin.rev (tr g • x) y) = frac n (dot n ιT ⊤ Fin.rev x (tr g⁻¹ • y))
    congr 1
    rw [dot_apply, dot_apply]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [tr_val, tr_val, ← cdot_sh n (g.toAdd (ιT j)) (x.1 j), ← sh_add]
    have : g.toAdd (ιT j) + (g⁻¹).toAdd (ιT j.rev) = 0 := by rw [toAdd_inv, Pi.neg_apply]; exact add_neg_cancel _
    rw [this, sh_zero]
  have hW : Subsingleton (toric n).W₁ := by
    have : ⨆ a, (toric n).planonModule a = ⊤ := by
      rw [eq_top_iff]
      intro x _
      by_cases hx : x = 0
      · rw [hx]; exact Submodule.zero_mem _
      · have h := planon_of n ιT ⊤ (k := 2) hx (fun j hj => absurd rfl hj)
        exact Submodule.mem_iSup_of_mem (⟨_, x, h.1, rfl⟩ : (toric n).Orientation) (Submodule.subset_span ⟨h.1, rfl⟩)
    exact ⟨fun u v => by
      obtain ⟨x, rfl⟩ := Submodule.mkQ_surjective _ u
      obtain ⟨y, rfl⟩ := Submodule.mkQ_surjective _ v
      rw [← sub_eq_zero, ← map_sub]
      exact (Submodule.Quotient.mk_eq_zero _).mpr (this ▸ Submodule.mem_top)⟩
  obtain ⟨-, -, -, -, ⟨e⟩⟩ := (toric n).constraint_group_dual (toric_modular n) tt (tt_transverse n ιT ⊤) _ hΦ
  exact ⟨toric_modular n, tt, tt_transverse n ιT ⊤, _, hΦ, hW, e.toEquiv.subsingleton⟩

end Toric

end R11.Ex

#print axioms R11.Ex.negative_control
#print axioms R11.Ex.toric_satisfies_all
