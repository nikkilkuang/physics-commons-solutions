import D_example
import PC4933.Compact

/-!
# The hypotheses of Proposition 13 can be satisfied

If a p-theory carries a symmetric invariant form `β` on all of `S` that extends the pairing of the planons and identifies `S` with the group of its local functionals, then for every `m > 0` the group
`S / (w ^ m - 1) S` with the form `Σ_k β(x, w ^ {mk} y)` is a compactification along `w ^ m` (`ofForm`).  The `ℤ_n` X-cube model has such a form (`xcube_compactification`).  So for this model all
hypotheses of Proposition 13(3) hold, with `K = 1`, and the proposition gives `C ≅ Hom(W₁, ℚ/ℤ)` once more (`xcube_by_compactification`).
-/

open Module PC4933 R11.Ex

noncomputable section

namespace CompX

section Form

variable {T S : Type*} [CommGroup T] [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S]

/-- `y ↦ g y - y` -/
def dif (g : T) : S →ₗ[MonoidAlgebra ℤ T] S where
  toFun y := tr g • y - y
  map_add' x y := by rw [smul_add]; abel
  map_smul' r y := by rw [RingHom.id_apply, smul_sub, smul_comm]

theorem dif_apply (g : T) (y : S) : dif g y = tr g • y - y := rfl

/-- `S / (g - 1) S` -/
abbrev Per (S : Type*) [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (g : T) : Type _ := S ⧸ LinearMap.range (dif g : S →ₗ[MonoidAlgebra ℤ T] S)

variable (β : S →+ S →+ QZ) (symm : ∀ x y, β x y = β y x) (inv : ∀ (g : T) (x y : S), β (tr g • x) (tr g • y) = β x y)

include symm inv in
theorem trace_symm (g : T) (x y : S) : trace g (β x) y = trace g (β y) x := by
  unfold trace
  rw [← finsum_comp_equiv (Equiv.neg ℤ)]
  refine finsum_congr fun k => ?_
  rw [← inv (g ^ k), ← tr_mul_smul, Equiv.neg_apply, ← zpow_add, add_neg_cancel, zpow_zero, tr_one_smul, symm]

variable {g : T} (loc : ∀ x, IsLocal g (β x))

/-- `Σ_k β(x, g ^ k y)` as a form on `S` -/
def form₀ : S →+ S →+ QZ :=
  AddMonoidHom.mk' (fun x => AddMonoidHom.mk' (trace g (β x)) (trace_add (loc x))) (fun x y => AddMonoidHom.ext fun z => by
    change trace g (β (x + y)) z = trace g (β x) z + trace g (β y) z
    rw [map_add, trace_add_left (loc x) (loc y)])

theorem form₀_apply (x y : S) : form₀ β loc x y = trace g (β x) y := rfl

/-- the form with the second argument in `S / (g - 1) S` -/
def form₁ (x : S) : Per S g →+ QZ :=
  QuotientAddGroup.lift (LinearMap.range (dif g : S →ₗ[MonoidAlgebra ℤ T] S)).toAddSubgroup (form₀ β loc x) (by
    rintro _ ⟨y, rfl⟩
    exact trace_sub_eq_zero (loc x) y)

theorem form₁_mk (x y : S) : form₁ β loc x (Submodule.Quotient.mk y) = trace g (β x) y := rfl

/-- the same form on `S / (g - 1) S` -/
def form : Per S g →+ Per S g →+ QZ :=
  QuotientAddGroup.lift (LinearMap.range (dif g : S →ₗ[MonoidAlgebra ℤ T] S)).toAddSubgroup
    (AddMonoidHom.mk' (form₁ β loc) (fun x y => AddMonoidHom.ext fun b => by
      obtain ⟨z, rfl⟩ := Submodule.mkQ_surjective _ b
      exact DFunLike.congr_fun (map_add (form₀ β loc) x y) z))
    (by
      rintro _ ⟨y, rfl⟩
      refine AddMonoidHom.ext fun b => ?_
      obtain ⟨z, rfl⟩ := Submodule.mkQ_surjective _ b
      change trace g (β (tr g • y - y)) z = 0
      rw [trace_symm β symm inv]
      exact trace_sub_eq_zero (loc z) y)

theorem form_mk (x y : S) : form β symm inv loc (Submodule.Quotient.mk x) (Submodule.Quotient.mk y) = trace g (β x) y := rfl

/-- If `β` identifies `S` with the local functionals, the form on `S / (g - 1) S` is nondegenerate. -/
theorem form_nondeg (surj : ∀ φ : S →+ QZ, IsLocal g φ → ∃ x, β x = φ) (inj : ∀ x, β x = 0 → x = 0) (a : Per S g)
    (h : ∀ b, form β symm inv loc a b = 0) : a = 0 := by
  obtain ⟨x, rfl⟩ := Submodule.mkQ_surjective _ a
  have h0 : ∀ y, trace g (β x) y = 0 := fun y => h (Submodule.Quotient.mk y)
  obtain ⟨ψ, hψ, hψ'⟩ := exists_extension (τ := g) (dif g : S →ₗ[MonoidAlgebra ℤ T] S) LinearMap.id (fun _ => rfl) (loc x) h0
  obtain ⟨z, rfl⟩ := surj ψ hψ
  rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
  refine ⟨-(tr g⁻¹ • z), ?_⟩
  refine (sub_eq_zero.mp (inj _ (AddMonoidHom.ext fun y => ?_))).symm
  rw [map_sub, AddMonoidHom.sub_apply, ← hψ', dif_apply, dif_apply, map_sub, smul_neg, ← tr_mul_smul, mul_inv_cancel, tr_one_smul, sub_neg_eq_add, map_add, map_neg,
    AddMonoidHom.add_apply, AddMonoidHom.neg_apply, AddMonoidHom.zero_apply]
  have h1 := inv g (tr g⁻¹ • z) y
  rw [← tr_mul_smul, mul_inv_cancel, tr_one_smul] at h1
  rw [h1]; abel

variable (P : PTheory T S)

/-- the compactification along `w ^ m` given by the form `β` -/
def ofForm (w : T) (m : ℕ) (loc : ∀ x, IsLocal (w ^ m) (β x)) (surj : ∀ φ : S →+ QZ, IsLocal (w ^ m) φ → ∃ x, β x = φ) (inj : ∀ x, β x = 0 → x = 0)
    (hW : ∀ a : P.Orientation, P.eta (w ^ m) ∉ a.1)
    (ext : ∀ (a : P.Orientation) (p : P.planonModule a) (x : S), β p x = frac P.n (P.pair a p x)) : P.AbelianCompactification w m (Per S (w ^ m)) where
  B := form β symm inv loc
  symm a b := by
    obtain ⟨x, rfl⟩ := Submodule.mkQ_surjective _ a
    obtain ⟨y, rfl⟩ := Submodule.mkQ_surjective _ b
    exact trace_symm β symm inv _ x y
  nondeg := form_nondeg β symm inv loc surj inj
  τ :=
    { toFun := fun a => tr w • a
      invFun := fun a => tr w⁻¹ • a
      left_inv := fun a => by change tr w⁻¹ • tr w • a = a; rw [← tr_mul_smul, inv_mul_cancel, tr_one_smul]
      right_inv := fun a => by change tr w • tr w⁻¹ • a = a; rw [← tr_mul_smul, mul_inv_cancel, tr_one_smul]
      map_add' := smul_add _ }
  τ_B a b := by
    obtain ⟨x, rfl⟩ := Submodule.mkQ_surjective _ a
    obtain ⟨y, rfl⟩ := Submodule.mkQ_surjective _ b
    change trace (w ^ m) (β (tr w • x)) (tr w • y) = trace (w ^ m) (β x) y
    unfold trace
    exact finsum_congr fun k => by rw [smul_comm, inv]
  τ_pow a := by
    obtain ⟨x, rfl⟩ := Submodule.mkQ_surjective _ a
    have h1 : ∀ j : ℕ, (fun a : Per S (w ^ m) => tr w • a)^[j] ((LinearMap.range (dif (w ^ m) : S →ₗ[MonoidAlgebra ℤ T] S)).mkQ x) = (LinearMap.range (dif (w ^ m))).mkQ (tr (w ^ j) • x) := by
      intro j
      induction j with
      | zero => rw [pow_zero, tr_one_smul]; rfl
      | succ j ih => rw [Function.iterate_succ_apply', ih, ← map_smul, ← tr_mul_smul, pow_succ']
    refine (h1 m).trans ?_
    rw [← sub_eq_zero, ← map_sub, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
    exact ⟨x, rfl⟩
  ι := (LinearMap.range (dif (w ^ m) : S →ₗ[MonoidAlgebra ℤ T] S)).mkQ.toAddMonoidHom
  ι_tr x := rfl
  ι_ker x := by
    change (LinearMap.range (dif (w ^ m) : S →ₗ[MonoidAlgebra ℤ T] S)).mkQ x = 0 ↔ _
    rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
    exact ⟨fun ⟨y, hy⟩ => ⟨y, hy.symm⟩, fun ⟨y, hy⟩ => ⟨y, hy.symm⟩⟩
  ι_B a p x := by
    change trace (w ^ m) (β p) x = _
    rw [PTheory.finsum_pair]
    unfold trace
    rw [AddMonoidHom.map_finsum _ (PTheory.isLocal_pair (hW a) p x)]
    exact finsum_congr fun k => ext a p _

end Form

/-! ### the X-cube model -/

variable (n : ℕ)

/-- the point-like sectors of the X-cube model -/
abbrev SX : Type := SV n ιX (VX n)

/-- moving one argument of `σ` to the other side -/
theorem σ_swap (p f : L n) : σ n f p = aug n p * aug n f - σ n (sh n 1 p) f := by
  induction p using Finsupp.induction_linear with
  | zero => simp
  | add p q hp hq => rw [map_add, hp, hq, map_add, map_add, map_add, AddMonoidHom.add_apply]; ring
  | single i a =>
    induction f using Finsupp.induction_linear with
    | zero => simp
    | add p q hp hq => rw [map_add, AddMonoidHom.add_apply, hp, hq, map_add, map_add]; ring
    | single j b =>
      rw [sh_single, σ_single, σ_single, tail_single, tail_single, aug_single, aug_single]
      rcases lt_or_ge i j with h | h
      · rw [ite_eq_right (by omega), ite_eq_left (by omega)]; ring
      · rw [ite_eq_left (by omega), ite_eq_right (by omega)]; ring

theorem brX_symm (x y : SX n) : brX n x y = brX n y x := by
  rw [brX_apply, brX_apply]
  exact Finset.sum_congr rfl fun μ _ => add_comm _ _

theorem brX_inv (g : T3) (x y : SX n) : brX n (tr g • x) (tr g • y) = brX n x y := by
  rw [brX_apply, brX_apply]
  refine Finset.sum_congr rfl fun μ _ => ?_
  rw [tr_val, tr_val, tr_val, tr_val]
  change σ n (sh n (g.toAdd μ) _) (sh n (g.toAdd μ) _) + σ n (sh n (g.toAdd μ) _) (sh n (g.toAdd μ) _) = _
  rw [σ_sh, σ_sh]

/-- the signs: `+` for the first component (fractons), `-` for the second one (lineons) -/
def εX : JX → ZMod n := fun j => if j.2 = 0 then 1 else -1

theorem VX_dual' (c : JX → ZMod n) : c ∈ VX n ↔ ∀ d ∈ VX n, ∑ j, εX n j * (c j * d (τX j)) = 0 := by
  -- change the sign of the first component of `d`
  have key : ∀ d ∈ VX n, (fun j : JX => εX n j * d j) ∈ VX n := by
    rintro d ⟨h1, h2, h3⟩
    refine ⟨?_, ?_, ?_⟩
    · change εX n (0, 0) * _ = εX n (1, 0) * _; rw [h1]; rfl
    · change εX n (1, 0) * _ = εX n (2, 0) * _; rw [h2]; rfl
    · change (-1 : ZMod n) * _ + (-1) * _ + (-1) * _ = 0; linear_combination -h3
  have hε : ∀ j, εX n (τX j) = - εX n j := by
    rintro ⟨μ, s⟩
    fin_cases s
    · rfl
    · exact (neg_neg _).symm
  have hε2 : ∀ j, εX n j * εX n j = 1 := by
    rintro ⟨μ, s⟩
    fin_cases s
    · exact one_mul 1
    · exact (neg_mul_neg _ _).trans (one_mul 1)
  rw [VX_dual]
  constructor
  · intro h d hd
    have h1 := h _ (key d hd)
    have h2 : ∑ j, εX n j * (c j * d (τX j)) = - ∑ j, (1 : JX → ZMod n) j * (c j * (εX n (τX j) * d (τX j))) := by
      rw [← Finset.sum_neg_distrib]
      exact Finset.sum_congr rfl fun j _ => by rw [hε, Pi.one_apply]; ring
    rw [h2, h1, neg_zero]
  · intro h d hd
    have h1 := h _ (key d hd)
    have h2 : ∑ j, (1 : JX → ZMod n) j * (c j * d (τX j)) = - ∑ j, εX n j * (c j * (εX n (τX j) * d (τX j))) := by
      rw [← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [hε, Pi.one_apply]
      linear_combination (- (c j * d (τX j))) * hε2 j
    rw [h2, h1, neg_zero]

theorem εX_sq (j : JX) : εX n j * εX n j = 1 := by
  obtain ⟨μ, s⟩ := j
  fin_cases s
  · exact one_mul 1
  · exact (neg_mul_neg _ _).trans (one_mul 1)

/-- shift the lineon components by one -/
def sl (k : ℤ) (x : SX n) : SX n := ⟨fun j => if j.2 = 0 then x.1 j else sh n k (x.1 j), by
  have h : augM n ιX (fun j => if j.2 = 0 then x.1 j else sh n k (x.1 j)) = augM n ιX x.1 := by
    funext j
    change aug n (if j.2 = 0 then x.1 j else sh n k (x.1 j)) = aug n (x.1 j)
    split_ifs
    · rfl
    · exact aug_sh n k _
  change augM n ιX (fun j => if j.2 = 0 then x.1 j else sh n k (x.1 j)) ∈ VX n
  rw [h]; exact x.2⟩

/-- the braiding form is the form `β` of `D_example.lean`, with signs, after this shift -/
theorem brX_eq (x y : SX n) : brX n x y = β n ιX (VX n) τX (εX n) (sl n 1 x) y := by
  rw [brX_apply, β_apply, sum_JX, Fin.sum_univ_three]
  have h0 : ∀ μ : Fin 3, εX n (μ, 0) * σ n ((sl n 1 x).1 (μ, 0)) (y.1 (τX (μ, 0))) = σ n (x.1 (μ, 0)) (y.1 (μ, 1)) := fun μ => one_mul _
  have h1 : ∀ μ : Fin 3, εX n (μ, 1) * σ n ((sl n 1 x).1 (μ, 1)) (y.1 (τX (μ, 1))) = - σ n (sh n 1 (x.1 (μ, 1))) (y.1 (μ, 0)) := fun μ => neg_one_mul _
  rw [h0, h0, h0, h1, h1, h1, σ_swap n (x.1 (0, 1)), σ_swap n (x.1 (1, 1)), σ_swap n (x.1 (2, 1))]
  obtain ⟨-, -, h2⟩ := x.2
  obtain ⟨h3, h4, -⟩ := y.2
  change aug n (x.1 (0, 1)) + aug n (x.1 (1, 1)) + aug n (x.1 (2, 1)) = 0 at h2
  change aug n (y.1 (0, 0)) = aug n (y.1 (1, 0)) at h3
  change aug n (y.1 (1, 0)) = aug n (y.1 (2, 0)) at h4
  rw [h3, h4]
  linear_combination aug n (y.1 (2, 0)) * h2

theorem sl_sl (x : SX n) : sl n 1 (sl n (-1) x) = x := by
  refine SV_ext n ιX (VX n) fun j => ?_
  change (if j.2 = 0 then (if j.2 = 0 then x.1 j else sh n (-1) (x.1 j)) else sh n 1 (if j.2 = 0 then x.1 j else sh n (-1) (x.1 j))) = x.1 j
  split_ifs
  · rfl
  · rw [← sh_add, add_neg_cancel, sh_zero]

variable [NeZero n]

/-- the braiding form with values in `ℚ/ℤ` -/
def eX : SX n →+ SX n →+ QZ := AddMonoidHom.mk' (fun x => (frac n).comp (brX n x)) (fun x y => AddMonoidHom.ext fun z => by
  change frac n (brX n (x + y) z) = frac n (brX n x z) + frac n (brX n y z)
  rw [map_add, AddMonoidHom.add_apply, map_add])

theorem eX_apply (x y : SX n) : eX n x y = frac n (brX n x y) := rfl

theorem eX_local (x : SX n) : IsLocal tt (eX n x) := by
  intro y
  refine (β_local n ιX (VX n) τX (εX n) (VX_dual' n) (sl n 1 x) y).subset fun k hk h => hk ?_
  rw [eX_apply, brX_eq, h, map_zero]

theorem eX_surjective (φ : SX n →+ QZ) (hφ : IsLocal tt φ) : ∃ x, eX n x = φ := by
  obtain ⟨x, hx⟩ := Φ_surjective n ιX (VX n) τX (εX n) τX_τX (εX_sq n) (VX_dual' n) ⟨φ, hφ⟩
  refine ⟨sl n (-1) x, AddMonoidHom.ext fun y => ?_⟩
  rw [eX_apply, brX_eq, sl_sl, ← Φhom_apply n ιX (VX n) τX (εX n) (VX_dual' n), hx]

theorem eX_injective (x : SX n) (h : eX n x = 0) : x = 0 := by
  by_contra hx
  obtain ⟨a, p, hp⟩ := xcube_modular n x hx
  apply hp
  refine (injective_iff_map_eq_zero _).mp (frac_injective n) _ ?_
  change frac n (brX n p.1 x) = 0
  rw [brX_symm, ← eX_apply, h, AddMonoidHom.zero_apply]

theorem tt_pow_transverse (a : (xcube n).Orientation) {m : ℕ} (hm : 0 < m) : (xcube n).eta (tt ^ m) ∉ a.1 := fun h => by
  refine tt_transverse n ιX (VX n) a ?_
  have h1 : (xcube n).eta (tt ^ m) = (m : ℝ) • (xcube n).η (Additive.ofMul tt) := by
    change (xcube n).η (Additive.ofMul (tt ^ m)) = _
    rw [ofMul_pow, map_nsmul, Nat.cast_smul_eq_nsmul]
  rw [h1] at h
  exact (Submodule.smul_mem_iff _ (by exact_mod_cast hm.ne')).mp h

/-- For every length `m ≥ 1` the `ℤ_n` X-cube model has a compactification along `tt ^ m` in which all anyons come from point-like sectors. -/
theorem xcube_compactification {m : ℕ} (hm : 0 < m) :
    ∃ (A : Type) (_ : AddCommGroup A) (κ : (xcube n).AbelianCompactification tt m A), Function.Surjective κ.ι :=
  ⟨_, _, ofForm (eX n) (fun x y => congrArg (frac n) (brX_symm n x y)) (fun g x y => congrArg (frac n) (brX_inv n g x y)) (xcube n) tt m
    (fun x => by have h := (eX_local n x).zpow (j := m) (by exact_mod_cast hm.ne'); rwa [zpow_natCast] at h) (fun φ hφ => eX_surjective n φ (hφ.of_pow hm)) (eX_injective n)
    (fun a => tt_pow_transverse n a hm) (fun _ _ _ => rfl), Submodule.mkQ_surjective _⟩

/-- Proposition 13(3) applies to the `ℤ_n` X-cube model, with `K = 1`. -/
theorem xcube_by_compactification : Nonempty ((xcube n).C ≃+ ((xcube n).W₁ →+ QZ)) := by
  refine (PTheory.constraint_group_dual_of_bounded (xcube_modular n) tt (tt_transverse n ιX (VX n)) 1 fun r hr => ?_).2.2.2.1
  obtain ⟨A, _, κ, hκ⟩ := xcube_compactification n hr
  have h1 : κ.ι.range = ⊤ := AddMonoidHom.range_eq_top.mpr hκ
  exact ⟨r, hr, dvd_rfl, A, _, κ, by rw [h1, AddSubgroup.index_top]; exact one_ne_zero, by rw [h1, AddSubgroup.index_top]⟩

end CompX

#print axioms CompX.xcube_compactification
#print axioms CompX.xcube_by_compactification
