import Ey4
/-! Non-vacuity, part 5: the complex `0 → R_2 → R_2² → R_2 → 0` of the stack of layers of Wen's plaquette model is a `NondegBFC`, for coefficients
`ℚ/ℤ` and `ℝ/ℤ` -/
open PC4933 Module CategoryTheory
noncomputable section
namespace Ey

variable {E : Type} [AddCommGroup E] (cf : Coeff E)

section perfect
variable {A : Type} [AddCommGroup A] (w : A →+ A →+ QZ)

/-- `d ↦ comm(·, d)` -/
def ThA : Lat T A →ₗ[MonoidAlgebra ℤ T] LocDual T (Lat T A) :=
  linOfTr (AddMonoidHom.mk' (fun d => ⟨toDual (AddMonoidHom.mk' (fun l => PC4933.comm w l d) (fun l l' => comm_add_left _ _ _ _)),
     fun l => comm_local w l d⟩) (fun d d' => Subtype.ext (Dual.ext fun l => comm_add_right _ _ _ _)))
   (fun g d => Subtype.ext (Dual.ext fun l => by
      change PC4933.comm w l (tr g • d) = (tr g • (toDual (AddMonoidHom.mk' (fun l => PC4933.comm w l d) (fun l l' => comm_add_left _ _ _ _)) : Dual (Lat T A))) l
      rw [Dual.tr_smul_apply]
      change _ = PC4933.comm w (tr g⁻¹ • l) d
      rw [comm_tr_left, inv_inv]))
theorem ThA_apply (d l : Lat T A) : (ThA w d : Dual (Lat T A)) l = PC4933.comm w l d := rfl

theorem ThA_injective (hinj : ∀ d, (∀ a, w a d = 0) → d = 0) {d : Lat T A} (h : ∀ l, PC4933.comm w l d = 0) : d = 0 :=
  Lat.ext fun g => hinj _ fun a => by rw [← comm_sg]; exact h _

theorem ThA_surjective [Finite A] (hinj : ∀ d, (∀ a, w a d = 0) → d = 0) (hsurj : ∀ χ : A →+ QZ, ∃ d, ∀ a, w a d = χ a) :
    Function.Surjective (ThA w) := by
  intro ξ
  let χ : T → A →+ QZ := fun g => AddMonoidHom.mk' (fun a => (ξ : Dual (Lat T A)) (sg g a)) (fun a b => by
    rw [← map_add]; congr 1; exact Finsupp.single_add g a b)
  have h2 : ∀ g : T, ∃ d : A, ∀ a, w a d = (ξ : Dual (Lat T A)) (sg g a) := fun g => hsurj (χ g)
  choose f hf using h2
  have hfin : {g | f g ≠ 0}.Finite := by
    refine (Set.finite_iUnion fun a : A => ξ.2 (sg 1 a)).subset fun g hg => ?_
    by_contra hne
    apply hg
    apply hinj
    intro a
    by_contra h1
    refine hne (Set.mem_iUnion.mpr ⟨a, ?_⟩)
    change (ξ : Dual (Lat T A)) (tr g • sg 1 a) ≠ 0
    rw [tr_sg, mul_one, ← hf]; exact h1
  let d : Lat T A := (Finsupp.ofSupportFinite f hfin : T →₀ A)
  have hd : ∀ g, d g = f g := fun g => rfl
  refine ⟨d, Subtype.ext (Dual.ext fun l => ?_)⟩
  rw [ThA_apply]
  induction l using lat_induction with
  | h0 => rw [comm_zero_left, map_zero]
  | ha f g hf hg => rw [comm_add_left, map_add, hf, hg]
  | hs g b => rw [comm_sg, hd, hf]

/-- the pairing as a map to the dual module: `(lamC d)(c)(h) = ι (comm (h c) d)` -/
def lamC : Lat T A →ₗ[MonoidAlgebra ℤ T] DMod E T (Lat T A) :=
  linOfTr ((DMod.push cf.ι).comp ((toD (M := Lat T A)).toAddMonoidHom.comp (ThA w).toAddMonoidHom)) (fun g d => LinearMap.ext fun c => Lat.ext fun h => by
    change cf.ι (PC4933.comm w (tr h • c) (tr g • d)) = (tr g • (latMap cf.ι (toD (ThA w d) c))) h
    rw [Lat.tr_smul_apply]
    change _ = cf.ι (PC4933.comm w (tr (g⁻¹ * h) • c) d)
    conv_rhs => rw [tr_mul_smul, comm_tr_left, inv_inv])
theorem lamC_apply (d c : Lat T A) (h : T) : (lamC cf w d c) h = cf.ι (PC4933.comm w (tr h • c) d) := rfl

theorem iota_injective : Function.Injective cf.ι := Function.LeftInverse.injective cf.ρ_ι

theorem lamC_bijective [Finite A] (hinj : ∀ d, (∀ a, w a d = 0) → d = 0) (hsurj : ∀ χ : A →+ QZ, ∃ d, ∀ a, w a d = χ a)
    (h2 : ∀ a : A, 2 • a = 0) : Function.Bijective (lamC cf w) := by
  constructor
  · rw [injective_iff_map_eq_zero]
    intro d hd
    refine ThA_injective w hinj fun l => ?_
    have h1 := lamC_apply cf w d l 1
    rw [hd, tr_one_smul] at h1
    exact (injective_iff_map_eq_zero _).mp (iota_injective cf) _ h1.symm
  · intro f
    obtain ⟨ζ, hζ⟩ := toD_surjective (M := Lat T A) (DMod.push cf.ρ f)
    obtain ⟨d, hd⟩ := ThA_surjective w hinj hsurj ζ
    refine ⟨d, LinearMap.ext fun c => Lat.ext fun h => ?_⟩
    have e1 : (lamC cf w d c) h = cf.ι ((toD (ThA w d) c) h) := rfl
    rw [e1, hd, hζ, DMod.push_apply]
    obtain ⟨δ, hδ⟩ := cf.exists_div 2 two_pos
    have h3 := hδ ((f c) h)
    have h4 : 2 • (f c) h = 0 := by
      have h5 : 2 • c = 0 := Lat.ext fun g => h2 (c g)
      have h6 : 2 • f c = 0 := by rw [← map_nsmul, h5, map_zero]
      exact congrArg (fun z : Lat T E => z h) h6
    rw [← map_nsmul, h4, map_zero] at h3
    exact (sub_eq_zero.mp h3.symm).symm

end perfect

/-! ### the complex -/

/-- the terms -/
def XX : ℤ → ModuleCat.{0} (MonoidAlgebra ℤ T)
  | 1 => ModuleCat.of _ (Lat T F2)
  | 0 => ModuleCat.of _ (Lat T V)
  | -1 => ModuleCat.of _ (Lat T F2)
  | _ => ModuleCat.of _ PUnit

theorem XX_sub (i : ℤ) (h1 : i ≠ 1) (h2 : i ≠ 0) (h3 : i ≠ -1) : Subsingleton (XX i) := by
  unfold XX; split
  · exact absurd rfl h1
  · exact absurd rfl h2
  · exact absurd rfl h3
  · exact inferInstanceAs (Subsingleton PUnit)

/-- the differentials -/
def dd : ∀ i j : ℤ, XX i ⟶ XX j
  | 1, 0 => ModuleCat.ofHom M
  | 0, -1 => ModuleCat.ofHom syn2
  | _, _ => 0

theorem hom_eq_of_source {X Y : ModuleCat.{0} (MonoidAlgebra ℤ T)} (h : Subsingleton X) (f g : X ⟶ Y) : f = g :=
  ModuleCat.hom_ext (LinearMap.ext fun x => by rw [Subsingleton.elim x 0, map_zero, map_zero])
theorem hom_eq_of_target {X Y : ModuleCat.{0} (MonoidAlgebra ℤ T)} (h : Subsingleton Y) (f g : X ⟶ Y) : f = g :=
  ModuleCat.hom_ext (LinearMap.ext fun _ => Subsingleton.elim _ _)

theorem dd_zero (i j : ℤ) (h : j + 1 ≠ i) : dd i j = 0 := by
  match i, j, h with
  | 1, 0, h => exact absurd rfl h
  | 0, -1, h => exact absurd rfl h
  | Int.ofNat 0, Int.ofNat n, h => rfl
  | Int.ofNat 1, Int.ofNat (n+1), h => rfl
  | Int.ofNat (m+2), j, h => rfl
  | Int.negSucc m, j, h => rfl
  | Int.ofNat 0, Int.negSucc (n+1), h => rfl
  | Int.ofNat 1, Int.negSucc n, h => rfl

/-- the fusion complex -/
def FF : Cplx T where
  X := XX
  d := dd
  shape i j h := dd_zero i j h
  d_comp_d' i j k hij hjk := by
    change j + 1 = i at hij
    change k + 1 = j at hjk
    by_cases hk : k = -1
    · subst hk; obtain rfl : j = 0 := by omega
      obtain rfl : i = 1 := by omega
      exact ModuleCat.hom_ext (LinearMap.ext fun c => syn2_M c)
    · by_cases hk0 : k = 0
      · exact hom_eq_of_source (XX_sub i (by omega) (by omega) (by omega)) _ _
      · by_cases hk1 : k = 1
        · exact hom_eq_of_source (XX_sub i (by omega) (by omega) (by omega)) _ _
        · exact hom_eq_of_target (XX_sub k (by omega) (by omega) (by omega)) _ _

theorem FF_d10 : FF.d 1 0 = ModuleCat.ofHom M := rfl
theorem FF_d0m : FF.d 0 (-1) = ModuleCat.ofHom syn2 := rfl

theorem dual_sub (i : ℤ) (h1 : i ≠ 1) (h2 : i ≠ 0) (h3 : i ≠ -1) : Subsingleton ((dualComplex E FF).X i) := by
  have h : Subsingleton (XX (-i)) := XX_sub (-i) (by omega) (by omega) (by omega)
  refine ⟨fun (f g : DMod E T (XX (-i))) => ?_⟩
  exact LinearMap.ext fun x => by rw [Subsingleton.elim x 0, map_zero, map_zero]

/-! ### the braiding -/

theorem neg_eq'' {A : Type} [AddCommGroup A] (h : ∀ a : A, a + a = 0) (c : Lat T A) : -c = c :=
  neg_eq_of_add_eq_zero_left (Lat.ext fun g => h (c g))

theorem comm_neg {A : Type} [AddCommGroup A] (w : A →+ A →+ QZ) (h : ∀ a : A, a + a = 0) (c d : Lat T A) : - PC4933.comm w c d = PC4933.comm w c d := by
  refine neg_eq_of_add_eq_zero_left ?_
  rw [← comm_add_left, show c + c = 0 from Lat.ext fun g => h (c g), comm_zero_left]

theorem comm_symm {A : Type} [AddCommGroup A] (w : A →+ A →+ QZ) (h : ∀ a b : A, w a b = w b a) (c d : Lat T A) : PC4933.comm w c d = PC4933.comm w d c := by
  unfold PC4933.comm
  exact finsum_congr fun g => h _ _

theorem om_symm (a b : V) : om a b = om b a := by rw [om_apply, om_apply]; congr 1; ring
theorem m2_symm (a b : F2) : m2 a b = m2 b a := by rw [m2_apply, m2_apply, mul_comm]

theorem comm_M' (v : Lat T V) (c : Lat T F2) : PC4933.comm m2 (syn2 v) c = PC4933.comm om v (M c) := by
  rw [comm_symm m2 m2_symm, comm_symm om om_symm, comm_M]

/-- the components of `λ` -/
def ll : ∀ i : ℤ, XX i ⟶ (dualComplex E FF).X i
  | 1 => ModuleCat.ofHom (lamC cf m2)
  | 0 => ModuleCat.ofHom (lamC cf om)
  | -1 => ModuleCat.ofHom (lamC cf m2)
  | _ => 0

theorem unit_smul_eq {M : Type} [AddCommGroup M] (h : ∀ x : M, -x = x) (s : ℤˣ) (x : M) : s • x = x := by
  rcases Int.units_eq_one_or s with rfl | rfl
  · exact one_smul _ _
  · rw [Units.neg_smul, one_smul, h]

theorem dneg {A : Type} [AddCommGroup A] (h : ∀ a : A, a + a = 0) (f : DMod E T (Lat T A)) : -f = f :=
  LinearMap.ext fun c => by
    change -(f c) = f c
    rw [← map_neg, neg_eq'' h]

theorem two_V (a : V) : a + a = 0 := Prod.ext (two_eq _) (two_eq _)

/-- the braiding `λ : F → D(F)` -/
def lamF : FF ⟶ dualComplex E FF where
  f := ll cf
  comm' i j hij := by
    change j + 1 = i at hij
    by_cases hj : j = 0
    · subst hj; obtain rfl : i = 1 := by omega
      refine ModuleCat.hom_ext (LinearMap.ext fun (c : Lat T F2) => ?_)
      change (1 - 1 : ℤ).negOnePow • (DMod.map syn2 (lamC cf m2 c) : DMod E T (Lat T V)) = lamC cf om (M c)
      rw [unit_smul_eq (dneg two_V)]
      refine LinearMap.ext fun v => Lat.ext fun h => ?_
      change (lamC cf m2 c (syn2 v)) h = _
      rw [lamC_apply, lamC_apply, ← map_smul, comm_M']
    · by_cases hj1 : j = -1
      · subst hj1; obtain rfl : i = 0 := by omega
        refine ModuleCat.hom_ext (LinearMap.ext fun (v : Lat T V) => ?_)
        change (0 - 1 : ℤ).negOnePow • (DMod.map M (lamC cf om v) : DMod E T (Lat T F2)) = lamC cf m2 (syn2 v)
        rw [unit_smul_eq (dneg two_eq)]
        refine LinearMap.ext fun c => Lat.ext fun h => ?_
        change (lamC cf om v (M c)) h = _
        rw [lamC_apply, lamC_apply, ← map_smul, comm_M]
      · by_cases hj2 : j = 1
        · exact hom_eq_of_source (XX_sub i (by omega) (by omega) (by omega)) _ _
        · exact hom_eq_of_target (dual_sub j (by omega) (by omega) (by omega)) _ _

theorem m2_inj (d : F2) (h : ∀ a, m2 a d = 0) : d = 0 := by
  have h1 := h 1
  rw [m2_apply, one_mul] at h1
  exact (injective_iff_map_eq_zero (frac 2)).mp (frac_injective 2) _ h1
theorem m2_surj (χ : F2 →+ QZ) : ∃ d, ∀ a, m2 a d = χ a := by
  obtain ⟨d, hd⟩ := exists_frac 2 (χ 1) (by rw [← map_nsmul]; exact (congrArg χ (by decide)).trans (map_zero χ))
  refine ⟨d, fun a => ?_⟩
  obtain rfl | rfl : a = 0 ∨ a = 1 := by revert a; decide
  · rw [map_zero, map_zero]; rfl
  · rw [m2_apply, one_mul, hd]
theorem om_inj (d : V) (h : ∀ a, om a d = 0) : d = 0 := by
  have h1 := h (0, 1)
  have h2 := h (1, 0)
  rw [om_apply] at h1 h2
  have h3 := (injective_iff_map_eq_zero (frac 2)).mp (frac_injective 2) _ h1
  have h4 := (injective_iff_map_eq_zero (frac 2)).mp (frac_injective 2) _ h2
  refine Prod.ext ?_ ?_
  · change d.1 = 0
    have h5 : 0 * d.2 + 1 * d.1 = 0 := h3
    rwa [one_mul, zero_mul, zero_add] at h5
  · change d.2 = 0
    have h5 : 1 * d.2 + 0 * d.1 = 0 := h4
    rwa [one_mul, zero_mul, add_zero] at h5
theorem om_surj (χ : V →+ QZ) : ∃ d, ∀ a, om a d = χ a := by
  obtain ⟨d1, h1⟩ := m2_surj (χ.comp (AddMonoidHom.inr F2 F2))
  obtain ⟨d2, h2⟩ := m2_surj (χ.comp (AddMonoidHom.inl F2 F2))
  refine ⟨(d1, d2), fun a => ?_⟩
  have h3 : a = AddMonoidHom.inl F2 F2 a.1 + AddMonoidHom.inr F2 F2 a.2 := Prod.ext (add_zero _).symm (zero_add _).symm
  have h4 := h1 a.2
  have h5 := h2 a.1
  rw [m2_apply] at h4 h5
  conv_rhs => rw [h3, map_add]
  change _ = (χ.comp (AddMonoidHom.inl F2 F2)) a.1 + (χ.comp (AddMonoidHom.inr F2 F2)) a.2
  rw [← h4, ← h5, om_apply, ← map_add]

theorem ll_bijective (i : ℤ) : Function.Bijective (ll cf i).hom := by
  by_cases h1 : i = 1
  · subst h1; exact lamC_bijective cf m2 m2_inj m2_surj (fun a => (two_nsmul a).trans (two_eq a))
  · by_cases h0 : i = 0
    · subst h0; exact lamC_bijective cf om om_inj om_surj (fun a => (two_nsmul a).trans (two_V a))
    · by_cases h2 : i = -1
      · subst h2; exact lamC_bijective cf m2 m2_inj m2_surj (fun a => (two_nsmul a).trans (two_eq a))
      · have s1 := XX_sub i h1 h0 h2
        have s2 := dual_sub (E := E) i h1 h0 h2
        exact ⟨fun x y _ => Subsingleton.elim _ _, fun y => ⟨0, Subsingleton.elim _ _⟩⟩

theorem quasiIso_lamF : QuasiIso (lamF cf) := by
  have h : ∀ i, IsIso ((lamF cf).f i) := fun i => (ConcreteCategory.isIso_iff_bijective _).mpr (ll_bijective cf i)
  have : IsIso (lamF cf) := HomologicalComplex.Hom.isIso_of_components _
  infer_instance

/-! ### the other conditions -/

theorem exactAt_of_elt (F : Cplx T) {a b c : ℤ} (hab : b + 1 = a) (hbc : c + 1 = b)
    (h : ∀ x : F.X b, (F.d b c).hom x = 0 → ∃ y : F.X a, (F.d a b).hom y = x) : F.ExactAt b := by
  refine (F.exactAt_iff' a b c (by rw [ChainComplex.prev]; exact hab) (by rw [ChainComplex.next]; omega)).mpr ?_
  exact (ShortComplex.moduleCat_exact_iff _).mpr h

theorem exactAt_of_sub {i : ℤ} (h : Subsingleton (XX i)) : FF.ExactAt i :=
  exactAt_of_elt FF rfl (sub_add_cancel i 1) fun _ _ => ⟨0, h.elim _ _⟩

theorem tameF : Tame FF := by
  refine Or.inl ⟨2, two_pos, fun i => ?_⟩
  obtain ⟨e⟩ := exists_equiv_Rn (T := T) 2
  by_cases h1 : i = 1
  · subst h1; exact ⟨1, ⟨e.symm.trans (LinearEquiv.funUnique (Fin 1) _ _).symm⟩⟩
  · by_cases h0 : i = 0
    · subst h0
      let f : Lat T V →ₗ[MonoidAlgebra ℤ T] (Fin 2 → Lat T F2) := LinearMap.pi ![latMap (AddMonoidHom.fst F2 F2), latMap (AddMonoidHom.snd F2 F2)]
      have hf : Function.Bijective f := by
        constructor
        · intro a b hab
          refine Lat.ext fun g => Prod.ext ?_ ?_
          · exact congrArg (fun z : Fin 2 → Lat T F2 => z 0 g) hab
          · exact congrArg (fun z : Fin 2 → Lat T F2 => z 1 g) hab
        · intro z
          refine ⟨latMap (AddMonoidHom.inl F2 F2) (z 0) + latMap (AddMonoidHom.inr F2 F2) (z 1), ?_⟩
          funext k
          refine Lat.ext fun g => ?_
          fin_cases k
          · exact add_zero (z 0 g)
          · exact zero_add (z 1 g)
      exact ⟨2, ⟨(LinearEquiv.ofBijective f hf).trans (LinearEquiv.piCongrRight fun _ => e.symm)⟩⟩
    · by_cases h2 : i = -1
      · subst h2; exact ⟨1, ⟨e.symm.trans (LinearEquiv.funUnique (Fin 1) _ _).symm⟩⟩
      · have : Subsingleton (FF.X i) := XX_sub i h1 h0 h2
        exact ⟨0, ⟨{ (0 : FF.X i →ₗ[MonoidAlgebra ℤ T] (Fin 0 → Rn T 2)) with
          invFun := fun _ => 0
          left_inv := fun _ => Subsingleton.elim _ _
          right_inv := fun _ => Subsingleton.elim _ _ }⟩⟩

theorem fgF (i : ℤ) : Module.Finite (MonoidAlgebra ℤ T) (FF.X i) := by
  rcases tameF with ⟨n, hn, h⟩ | ⟨-, h⟩
  · obtain ⟨k, ⟨e⟩⟩ := h i; exact Module.Finite.equiv e.symm
  · obtain ⟨k, ⟨e⟩⟩ := h i; exact Module.Finite.equiv e.symm

theorem two_F (i : ℤ) (x : FF.X i) : 2 • x = 0 := by
  have hF : ∀ y : Lat T F2, 2 • y = 0 := fun y => Lat.ext fun g => (two_nsmul _).trans (two_eq (y g))
  have hV : ∀ y : Lat T V, 2 • y = 0 := fun y => Lat.ext fun g => (two_nsmul _).trans (two_V (y g))
  by_cases h1 : i = 1
  · subst h1; exact hF x
  · by_cases h0 : i = 0
    · subst h0; exact hV x
    · by_cases h2 : i = -1
      · subst h2; exact hF x
      · exact (XX_sub i h1 h0 h2).elim _ _

theorem fgT : Group.FG T := by
  have h1 : AddGroup.FG (Fin 3 → ℤ) := Module.Finite.iff_addGroup_fg.mp inferInstance
  have h2 : Group.FG (Multiplicative (Fin 3 → ℤ)) := inferInstance
  exact Group.fg_of_surjective (f := (Subgroup.topEquiv (G := Multiplicative (Fin 3 → ℤ))).symm.toMonoidHom) (Subgroup.topEquiv (G := Multiplicative (Fin 3 → ℤ))).symm.surjective

theorem hom_fg (i : ℤ) : Module.Finite (MonoidAlgebra ℤ T) (FF.homology i) := by
  have := fgT
  have hR : IsNoetherianRing (MonoidAlgebra ℤ T) := Algebra.FiniteType.isNoetherianRing ℤ _
  have := fgF i
  obtain ⟨σ, hσ, -⟩ := homology_elt FF (a := i + 1) (b := i) (c := i - 1) rfl (sub_add_cancel i 1)
  exact Module.Finite.of_surjective σ hσ

theorem hom_torsion (i : ℤ) (x : FF.homology i) : ∃ m : ℕ, 0 < m ∧ m • x = 0 := by
  obtain ⟨σ, hσ, -⟩ := homology_elt FF (a := i + 1) (b := i) (c := i - 1) rfl (sub_add_cancel i 1)
  obtain ⟨z, rfl⟩ := hσ x
  exact ⟨2, two_pos, by rw [← map_nsmul, show 2 • z = 0 from Subtype.ext (two_F i z.1), map_zero]⟩

/-- **the stack of layers of Wen's plaquette model as a nondegenerate braided fusion complex** -/
def bfc : NondegBFC T E where
  F := FF
  tame := tameF
  exact_pos i hi := by
    by_cases h1 : i = 1
    · subst h1
      refine exactAt_of_elt FF (a := 2) (b := 1) (c := 0) rfl rfl fun (x : Lat T F2) hx => ⟨0, ?_⟩
      have h2 : M x = 0 := hx
      rw [map_zero]; exact (M_injective (h2.trans (map_zero M).symm)).symm
    · exact exactAt_of_sub (XX_sub i h1 (by omega) (by omega))
  exact_lt i hi := exactAt_of_sub (XX_sub i (by omega) (by omega) (by omega))
  homology_fg := hom_fg
  homology_torsion := hom_torsion
  lam := lamF cf
  exact_zero := exactAt_of_elt FF (a := 1) (b := 0) (c := -1) rfl rfl fun (v : Lat T V) hv => exact_M (v := v) (by
    have h2 := FF_d0m ▸ hv
    exact h2)
  quasiIso := quasiIso_lamF cf

end Ey
