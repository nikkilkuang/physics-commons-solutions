import PC4933.Complexes
import PC4933.Complex

/-!
# The main theorem for nondegenerate braided fusion complexes

The terms of a tame complex are lattice modules; the elements of the dual module `D(M)` are the local functionals on `M`; the homology of the dual
complex in degree `-1` does not depend on whether the coefficients are `ℚ/ℤ` or `ℝ/ℤ`, because it is a torsion group.
-/

open Module CategoryTheory

noncomputable section

universe u

namespace PC4933

variable {T : Type u} [CommGroup T] {E : Type} [AddCommGroup E]

/-! ### The terms of a tame complex -/

/-- the function in `Lat T A` with value `x` at `1` and `0` elsewhere -/
def delta {A : Type*} [AddCommGroup A] (x : A) : Lat T A := (Finsupp.single 1 x : T →₀ A)

theorem smul_delta {A : Type*} [AddCommGroup A] (r : MonoidAlgebra ℤ T) (x : A) (h : T) : (r • (delta x : Lat T A)) h = r.coeff h • x := by
  classical
  induction r using MonoidAlgebra.induction_on with
  | of g =>
    change (tr g • (delta x : Lat T A)) h = _
    rw [Lat.tr_smul_apply]
    change (Finsupp.single 1 x : T →₀ A) (g⁻¹ * h) = (Finsupp.single g (1 : ℤ)) h • x
    rw [Finsupp.single_apply, Finsupp.single_apply]
    by_cases hg : h = g
    · rw [ite_eq_left hg, ite_eq_left (by rw [hg, inv_mul_cancel]), one_smul]
    · rw [ite_eq_right hg, ite_eq_right (fun h1 => hg (inv_mul_eq_one.mp h1).symm), zero_smul]
  | add r s hr hs => rw [add_smul, Lat.add_apply, hr, hs, ← add_smul]; rfl
  | smul z r hr =>
    rw [smul_assoc]
    change z • (r • (delta x : Lat T A)) h = (z • r).coeff h • x
    rw [hr, smul_smul]; rfl

/-- a cyclic abelian group `ℤ / I` gives `R / I R ≅ Lat T (ℤ / I)`; here for a generator `x` of `A` -/
theorem span_delta {A : Type*} [AddCommGroup A] {x : A} (hx : ∀ a : A, ∃ z : ℤ, z • x = a) :
    Function.Surjective (LinearMap.toSpanSingleton (MonoidAlgebra ℤ T) (Lat T A) (delta x)) := by
  intro y
  induction y using Finsupp.induction_linear with
  | zero => exact ⟨0, map_zero _⟩
  | add f g hf hg =>
    obtain ⟨r, rfl⟩ := hf
    obtain ⟨s, rfl⟩ := hg
    exact ⟨r + s, map_add _ _ _⟩
  | single h a =>
    obtain ⟨z, rfl⟩ := hx a
    refine ⟨z • tr h, Lat.ext fun k => ?_⟩
    rw [LinearMap.toSpanSingleton_apply, smul_delta]
    change (z • (Finsupp.single h (1 : ℤ))) k • x = (Finsupp.single h (z • x) : T →₀ A) k
    classical
    rw [smul_apply, Finsupp.single_apply, Finsupp.single_apply]
    split_ifs with hk
    · rw [smul_eq_mul, mul_one]
    · rw [smul_zero, zero_smul]

theorem exists_equiv_R : Nonempty (MonoidAlgebra ℤ T ≃ₗ[MonoidAlgebra ℤ T] Lat T ℤ) := by
  refine ⟨LinearEquiv.ofBijective (LinearMap.toSpanSingleton (MonoidAlgebra ℤ T) (Lat T ℤ) (delta 1)) ⟨?_, span_delta fun a => ⟨a, by simp⟩⟩⟩
  refine (injective_iff_map_eq_zero _).mpr fun r hr => ?_
  refine MonoidAlgebra.coeff_injective (Finsupp.ext fun h => ?_)
  have h1 : (r • (delta 1 : Lat T ℤ)) h = 0 := by
    rw [← LinearMap.toSpanSingleton_apply, hr]; rfl
  rw [smul_delta, smul_eq_mul, mul_one] at h1
  exact h1

theorem exists_equiv_Rn (n : ℕ) : Nonempty (Rn T n ≃ₗ[MonoidAlgebra ℤ T] Lat T (ZMod n)) := by
  let f := LinearMap.toSpanSingleton (MonoidAlgebra ℤ T) (Lat T (ZMod n)) (delta 1)
  have hf : Function.Surjective f := span_delta fun a => by
    obtain ⟨z, hz⟩ := ZMod.intCast_surjective a
    exact ⟨z, by rw [zsmul_eq_mul, mul_one, hz]⟩
  have hker : LinearMap.ker f = Ideal.span {(n : MonoidAlgebra ℤ T)} := by
    ext r
    rw [LinearMap.mem_ker, Ideal.mem_span_singleton']
    constructor
    · intro hr
      have h1 : ∀ h, (n : ℤ) ∣ r.coeff h := by
        intro h
        have h2 : (r • (delta 1 : Lat T (ZMod n))) h = 0 := by
          rw [← LinearMap.toSpanSingleton_apply]; exact DFunLike.congr_fun hr h
        rw [smul_delta, zsmul_eq_mul, mul_one] at h2
        exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp h2
      refine ⟨MonoidAlgebra.ofCoeff (Finsupp.mapRange (fun z : ℤ => z / n) (by simp) r.coeff), ?_⟩
      refine MonoidAlgebra.coeff_injective (Finsupp.ext fun h => ?_)
      rw [mul_comm, ← nsmul_eq_mul]
      change n • (r.coeff h / (n : ℤ)) = r.coeff h
      rw [nsmul_eq_mul]
      exact Int.mul_ediv_cancel' (h1 h)
    · rintro ⟨s, rfl⟩
      refine Lat.ext fun h => ?_
      change ((s * (n : MonoidAlgebra ℤ T)) • (delta 1 : Lat T (ZMod n))) h = 0
      rw [mul_comm, mul_smul, Nat.cast_smul_eq_nsmul]
      change n • (s • (delta 1 : Lat T (ZMod n))) h = 0
      rw [nsmul_eq_mul, ZMod.natCast_self, zero_mul]
  exact ⟨(Submodule.quotEquivOfEq _ _ hker.symm).trans (f.quotKerEquivOfSurjective hf)⟩

theorem exists_equiv_pi {A : Type} [AddCommGroup A] (k : ℕ) : Nonempty ((Fin k → Lat T A) ≃ₗ[MonoidAlgebra ℤ T] Lat T (Fin k → A)) := by
  let f : (Fin k → Lat T A) →ₗ[MonoidAlgebra ℤ T] Lat T (Fin k → A) := linOfTr
    (AddMonoidHom.mk' (fun x => (Finsupp.ofSupportFinite (fun h l => x l h) (by
      refine (Set.finite_iUnion fun l : Fin k => (x l).finite_support).subset fun h hh => ?_
      by_contra hne
      apply hh
      funext l
      by_contra h1
      exact hne (Set.mem_iUnion.mpr ⟨l, h1⟩)) : T →₀ (Fin k → A))) (fun x y => Finsupp.ext fun h => rfl))
    (fun g x => Lat.ext fun h => by
      rw [Lat.tr_smul_apply]
      funext l
      change (tr g • x l) h = x l (g⁻¹ * h)
      rw [Lat.tr_smul_apply])
  have hf : ∀ x h l, f x h l = x l h := fun x h l => rfl
  refine ⟨LinearEquiv.ofBijective f ⟨fun x y hxy => ?_, fun y => ?_⟩⟩
  · funext l
    refine Lat.ext fun h => ?_
    rw [← hf, hxy, hf]
  · refine ⟨fun l => (Finsupp.mapRange (fun v : Fin k → A => v l) rfl (y : T →₀ (Fin k → A)) : T →₀ A), Lat.ext fun h => ?_⟩
    funext l
    rfl

/-- the terms of a tame complex are lattice modules -/
theorem Tame.exists_equiv {F : Cplx T} (h : Tame F) (i : ℤ) :
    ∃ (V : Type) (_ : AddCommGroup V), Nonempty (F.X i ≃ₗ[MonoidAlgebra ℤ T] Lat T V) := by
  rcases h with ⟨n, _, h⟩ | ⟨_, h⟩
  · obtain ⟨k, ⟨e⟩⟩ := h i
    obtain ⟨e'⟩ := exists_equiv_Rn (T := T) n
    obtain ⟨e''⟩ := exists_equiv_pi (T := T) (A := ZMod n) k
    exact ⟨Fin k → ZMod n, inferInstance, ⟨(e.trans (LinearEquiv.piCongrRight fun _ => e')).trans e''⟩⟩
  · obtain ⟨k, ⟨e⟩⟩ := h i
    obtain ⟨e'⟩ := exists_equiv_R (T := T)
    obtain ⟨e''⟩ := exists_equiv_pi (T := T) (A := ℤ) k
    exact ⟨Fin k → ℤ, inferInstance, ⟨(e.trans (LinearEquiv.piCongrRight fun _ => e')).trans e''⟩⟩

/-- exactness in terms of elements -/
theorem exact_elt (F : Cplx T) {a b c : ℤ} (hab : b + 1 = a) (hbc : c + 1 = b) (h : F.ExactAt b) (x : F.X b) (hx : (F.d b c).hom x = 0) :
    ∃ y : F.X a, (F.d a b).hom y = x := by
  have h1 := (F.exactAt_iff' a b c (by rw [ChainComplex.prev]; exact hab) (by rw [ChainComplex.next]; omega)).mp h
  exact (ShortComplex.moduleCat_exact_iff _).mp h1 x hx

theorem d_d_elt (F : Cplx T) (a b c : ℤ) (x : F.X a) : (F.d b c).hom ((F.d a b).hom x) = 0 := by
  have h : (F.d b c).hom ((F.d a b).hom x) = (F.d a b ≫ F.d b c).hom x := rfl
  rw [h, F.d_comp_d]; rfl

/-- homology in terms of elements -/
theorem homology_elt (F : Cplx T) {a b c : ℤ} (hab : b + 1 = a) (hbc : c + 1 = b) :
    ∃ σ : LinearMap.ker (F.d b c).hom →ₗ[MonoidAlgebra ℤ T] F.homology b, Function.Surjective σ ∧ ∀ z, σ z = 0 ↔ ∃ x : F.X a, (F.d a b).hom x = z := by
  let I := (F.homologyIsoSc' a b c (by rw [ChainComplex.prev]; exact hab) (by rw [ChainComplex.next]; omega)).trans (F.sc' a b c).moduleCatHomologyIso
  let σ : LinearMap.ker (F.d b c).hom →ₗ[MonoidAlgebra ℤ T] F.homology b := I.toLinearEquiv.symm.toLinearMap ∘ₗ (LinearMap.range (F.sc' a b c).moduleCatToCycles).mkQ
  refine ⟨σ, I.toLinearEquiv.symm.surjective.comp (Submodule.mkQ_surjective _), fun z => ?_⟩
  have h1 : σ z = 0 ↔ (LinearMap.range (F.sc' a b c).moduleCatToCycles).mkQ z = 0 := map_eq_zero_iff I.toLinearEquiv.symm I.toLinearEquiv.symm.injective
  rw [h1, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
  constructor
  · rintro ⟨x, hx⟩
    exact ⟨x, congrArg Subtype.val hx⟩
  · rintro ⟨x, hx⟩
    exact ⟨x, Subtype.ext hx⟩

/-! ### The coefficient groups `ℚ/ℤ` and `ℝ/ℤ` -/

variable (E) in
/-- What is used of the coefficient group `E`: it contains `ℚ/ℤ` as a direct summand, and the complement is uniquely divisible. -/
structure Coeff where
  ι : QZ →+ E
  ρ : E →+ QZ
  ρ_ι : ∀ x, ρ (ι x) = x
  exists_div : ∀ m : ℕ, 0 < m → ∃ δ : E →+ E, ∀ x, m • δ x = x - ι (ρ x)

/-- rational BFCs -/
def coeffQZ : Coeff QZ where
  ι := AddMonoidHom.id QZ
  ρ := AddMonoidHom.id QZ
  ρ_ι _ := rfl
  exists_div m _ := ⟨0, fun x => by
    change m • (0 : QZ) = x - x
    rw [smul_zero, sub_self]⟩

/-- the inclusion `ℚ/ℤ → ℝ/ℤ` -/
def inclQR : QZ →+ RZ := QuotientAddGroup.map _ _ (Rat.castHom ℝ).toAddMonoidHom (by
  rintro q ⟨k, rfl⟩
  exact ⟨k, by simp⟩)

theorem inclQR_coe (q : ℚ) : inclQR (q : QZ) = ((q : ℝ) : RZ) := rfl

theorem inclQR_injective : Function.Injective inclQR := by
  refine (injective_iff_map_eq_zero _).mpr fun x hx => ?_
  obtain ⟨q, rfl⟩ := QuotientAddGroup.mk_surjective x
  change ((q : ℝ) : RZ) = 0 at hx
  obtain ⟨k, hk⟩ := (AddCircle.coe_eq_zero_iff (1 : ℝ)).mp hx
  refine (AddCircle.coe_eq_zero_iff (1 : ℚ)).mpr ⟨k, ?_⟩
  rw [zsmul_eq_mul, mul_one] at hk ⊢
  exact_mod_cast hk

/-- real BFCs -/
theorem exists_coeffRZ : Nonempty (Coeff RZ) := by
  -- `ℚ/ℤ` is a direct summand of `ℝ/ℤ`
  obtain ⟨ρ, hρ⟩ := CharacterModule.dual_surjective_of_injective inclQR.toIntLinearMap inclQR_injective (AddMonoidHom.id QZ : CharacterModule QZ)
  have hρ' : ∀ x, (ρ : RZ →+ QZ) (inclQR x) = x := fun x => DFunLike.congr_fun hρ x
  let ρ' : RZ →+ QZ := ρ
  refine ⟨⟨inclQR, ρ', hρ', fun m hm => ?_⟩⟩
  have hm0 : (m : ℝ) ≠ 0 := by exact_mod_cast hm.ne'
  -- multiplication by `m` is bijective on the complement `ker ρ`
  let μ : ρ'.ker →+ ρ'.ker := nsmulAddMonoidHom m
  have hμ : ∀ x, (μ x : RZ) = m • (x : RZ) := fun x => rfl
  have hinj : Function.Injective μ := by
    refine (injective_iff_map_eq_zero _).mpr fun ⟨x, hx⟩ h => ?_
    obtain ⟨r, rfl⟩ := QuotientAddGroup.mk_surjective x
    have h1 : ((m • r : ℝ) : RZ) = 0 := congrArg Subtype.val h
    obtain ⟨k, hk⟩ := (AddCircle.coe_eq_zero_iff (1 : ℝ)).mp h1
    rw [zsmul_eq_mul, mul_one, nsmul_eq_mul] at hk
    have h2 : (QuotientAddGroup.mk r : RZ) = inclQR (((k : ℚ) / m : ℚ) : QZ) := by
      rw [inclQR_coe]
      refine congrArg (QuotientAddGroup.mk (s := AddSubgroup.zmultiples (1 : ℝ))) ?_
      push_cast
      rw [hk]; field_simp
    have h3 : inclQR (((k : ℚ) / m : ℚ) : QZ) = 0 := by
      have h4 : ρ' (inclQR (((k : ℚ) / m : ℚ) : QZ)) = 0 := by rw [← h2]; exact hx
      rw [show ρ' (inclQR (((k : ℚ) / m : ℚ) : QZ)) = _ from hρ' _] at h4
      rw [h4, map_zero]
    exact Subtype.ext (h2.trans h3)
  have hsurj : Function.Surjective μ := by
    rintro ⟨x, hx⟩
    obtain ⟨r, rfl⟩ := QuotientAddGroup.mk_surjective x
    let y : RZ := ((r / m : ℝ) : RZ)
    have hy : m • y = (QuotientAddGroup.mk r : RZ) := by
      change ((m • (r / m) : ℝ) : RZ) = _
      refine congrArg (QuotientAddGroup.mk (s := AddSubgroup.zmultiples (1 : ℝ))) ?_
      rw [nsmul_eq_mul]; field_simp
    refine ⟨⟨y - inclQR (ρ' y), ?_⟩, Subtype.ext ?_⟩
    · change ρ' (y - inclQR (ρ' y)) = 0
      rw [map_sub, show ρ' (inclQR (ρ' y)) = _ from hρ' _, sub_self]
    · rw [hμ]
      change m • (y - inclQR (ρ' y)) = _
      rw [smul_sub, ← map_nsmul, ← map_nsmul, hy, show ρ' (QuotientAddGroup.mk r : RZ) = 0 from hx, map_zero, sub_zero]
  let e := AddEquiv.ofBijective μ ⟨hinj, hsurj⟩
  let κ : RZ →+ ρ'.ker := (AddMonoidHom.id RZ - inclQR.comp ρ').codRestrict _ fun x => by
    change ρ' (x - inclQR (ρ' x)) = 0
    rw [map_sub, show ρ' (inclQR (ρ' x)) = _ from hρ' _, sub_self]
  refine ⟨ρ'.ker.subtype.comp (e.symm.toAddMonoidHom.comp κ), fun x => ?_⟩
  change m • ((e.symm (κ x) : ρ'.ker) : RZ) = _
  rw [← hμ]
  exact congrArg Subtype.val (e.apply_symm_apply (κ x))

section push

variable {E' : Type} [AddCommGroup E']

/-- a homomorphism of the coefficient groups, applied to the values -/
def latMap (φ : E →+ E') : Lat T E →ₗ[MonoidAlgebra ℤ T] Lat T E' :=
  linOfTr (Finsupp.mapRange.addMonoidHom φ : (T →₀ E) →+ (T →₀ E')) (fun g x => Lat.ext fun h => by
    rw [Lat.tr_smul_apply]
    change φ ((tr g • x) h) = φ (x (g⁻¹ * h))
    rw [Lat.tr_smul_apply])

theorem latMap_apply (φ : E →+ E') (x : Lat T E) (h : T) : latMap φ x h = φ (x h) := rfl

variable {M : Type u} [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M]

/-- `D(M)` for different coefficient groups -/
def DMod.push (φ : E →+ E') : DMod E T M →+ DMod E' T M :=
  AddMonoidHom.mk' (fun f => (latMap φ).comp f) (fun _ _ => LinearMap.comp_add _ _ _)

theorem DMod.push_apply (φ : E →+ E') (f : DMod E T M) (m : M) (h : T) : (DMod.push φ f m) h = φ ((f m) h) := rfl

end push

section toD

variable {M : Type u} [AddCommGroup M] [Module (MonoidAlgebra ℤ T) M]

/-- the generating function `∑_h ζ(h m) h` of the values of a local functional on the translates of `m` -/
def gf (ζ : LocDual T M) (m : M) : Lat T QZ := (Finsupp.ofSupportFinite (fun h => (ζ : Dual M) (tr h • m)) (ζ.2 m) : T →₀ QZ)

theorem gf_apply (ζ : LocDual T M) (m : M) (h : T) : gf ζ m h = (ζ : Dual M) (tr h • m) := rfl

theorem gf_smul (ζ : LocDual T M) (r : MonoidAlgebra ℤ T) (m : M) : gf ζ (r • m) = conj T r • gf ζ m := by
  induction r using MonoidAlgebra.induction_on with
  | of g =>
    refine Lat.ext fun h => ?_
    rw [gf_apply, show (MonoidAlgebra.of ℤ T g) = tr g from rfl, conj_tr, Lat.tr_smul_apply, inv_inv, gf_apply, ← tr_mul_smul, mul_comm]
  | add r s hr hs =>
    rw [map_add, add_smul (conj T r), ← hr, ← hs]
    refine Lat.ext fun h => ?_
    rw [Lat.add_apply, gf_apply, gf_apply, gf_apply, add_smul, smul_add, map_add]
  | smul z r hr =>
    rw [show conj T (z • r) = z • conj T r from map_zsmul (conj T) z r, smul_assoc z (conj T r), ← hr]
    refine Lat.ext fun h => ?_
    change _ = z • gf ζ (r • m) h
    rw [gf_apply, gf_apply, smul_assoc, smul_comm, map_zsmul]

/-- local functionals `ζ : M → ℚ/ℤ` and elements of `D(M)` are the same: `f(m) = ∑_h ζ(h m) h` -/
def toD : LocDual T M →ₗ[MonoidAlgebra ℤ T] DMod QZ T M :=
  linOfTr (AddMonoidHom.mk' (fun ζ =>
    { toFun := gf ζ
      map_add' := fun m m' => Lat.ext fun h => by
        rw [Lat.add_apply, gf_apply, gf_apply, gf_apply, smul_add, map_add]
      map_smul' := gf_smul ζ })
    (fun ζ ζ' => LinearMap.ext fun m => Lat.ext fun h => rfl))
    (fun g ζ => LinearMap.ext fun m => Lat.ext fun h => by
      change gf (tr g • ζ) m h = (tr g • gf ζ m) h
      rw [Lat.tr_smul_apply, gf_apply, gf_apply]
      change (tr g • (ζ : Dual M)) (tr h • m) = _
      rw [Dual.tr_smul_apply, tr_mul_smul])

theorem toD_apply (ζ : LocDual T M) (m : M) (h : T) : (toD ζ m) h = (ζ : Dual M) (tr h • m) := rfl

theorem toD_surjective (f : DMod QZ T M) : ∃ ζ : LocDual T M, toD ζ = f := by
  let ζ : Dual M := toDual (AddMonoidHom.mk' (fun m => (f m) 1) (fun m m' => by rw [map_add]; rfl))
  have h1 : ∀ m h, ζ (tr h • m) = (f m) h := by
    intro m h
    change (f (tr h • m)) 1 = (f m) h
    rw [LinearMap.map_smulₛₗ, conj_tr, Lat.tr_smul_apply, inv_inv, mul_one]
  refine ⟨⟨ζ, fun m => (f m).finite_support.subset fun h hh => ?_⟩, LinearMap.ext fun m => Lat.ext fun h => h1 m h⟩
  change (f m) h ≠ 0
  rw [← h1]; exact hh

end toD

/-- the differential of the dual complex in terms of elements -/
theorem dual_d_apply (F : Cplx T) (i k : ℤ) (φ : DMod E T (F.X (-i))) :
    ((dualComplex E F).d i k).hom φ = (i - 1).negOnePow • DMod.map (F.d (-k) (-i)).hom φ := rfl

/-- `S ≅ S^⋆` for braided fusion complexes, for a group that is embedded as a subgroup of finite index in the translation group `G`. -/
theorem NondegBFC.selfDual_of_coarsening (c : Coeff E) (B : NondegBFC T E) {G S : Type*} [CommGroup G] [AddCommGroup S] [Module (MonoidAlgebra ℤ G) S]
    [Module (MonoidAlgebra ℤ T) S] (κ : Coarsening G T S) (e : B.F.homology (-1) ≃ₗ[MonoidAlgebra ℤ T] S) (P : PTheory G S) (hP : P.PlanonModular) :
    P.SelfDual κ := by
  have : Module.Finite (MonoidAlgebra ℤ T) S := by
    have := B.homology_fg (-1)
    exact Module.Finite.equiv e
  have := B.quasiIso
  obtain ⟨V₀, _, ⟨e₀⟩⟩ := B.tame.exists_equiv 0
  obtain ⟨V₁, _, ⟨e₁⟩⟩ := B.tame.exists_equiv (-1)
  obtain ⟨V₂, _, ⟨e₂⟩⟩ := B.tame.exists_equiv (-2)
  obtain ⟨σ, hσ, hσker⟩ := homology_elt B.F (a := 0) (b := -1) (c := -2) (by norm_num) (by norm_num)
  obtain ⟨σ', hσ', hσ'ker⟩ := homology_elt (dualComplex E B.F) (a := 0) (b := -1) (c := -2) (by norm_num) (by norm_num)
  let I := (isoOfQuasiIsoAt B.lam (-1)).toLinearEquiv
  -- the differentials of the dual complex
  let D₁ : DMod E T (B.F.X 1) →+ DMod E T (B.F.X 2) := (DMod.map (B.F.d 2 1).hom).toAddMonoidHom
  let D₀ : DMod E T (B.F.X 0) →+ DMod E T (B.F.X 1) := (DMod.map (B.F.d 1 0).hom).toAddMonoidHom
  have hD₁ : ∀ f : DMod E T (B.F.X 1), ((dualComplex E B.F).d (-1) (-2)).hom f = 0 ↔ D₁ f = 0 := by
    intro f
    have h1 : ∀ (s : ℤˣ) (f : DMod E T (B.F.X 2)), s • f = 0 ↔ f = 0 := fun s f => smul_eq_zero_iff_eq s
    exact h1 (-1 - 1 : ℤ).negOnePow (DMod.map (B.F.d 2 1).hom f)
  have hD₀ : ∀ f : DMod E T (B.F.X 1), (∃ g, ((dualComplex E B.F).d 0 (-1)).hom g = f) ↔ ∃ g, D₀ g = f := by
    intro f
    constructor
    · rintro ⟨g, hg⟩
      let g' : DMod E T (B.F.X 0) := g
      exact ⟨(((0 - 1 : ℤ).negOnePow : ℤˣ) : ℤ) • g', (map_zsmul D₀ _ g').trans hg⟩
    · rintro ⟨g, hg⟩
      let u : ℤˣ := (0 - 1 : ℤ).negOnePow
      let g' : DMod E T (B.F.X 0) := ((u⁻¹ : ℤˣ) : ℤ) • g
      refine ⟨g', ?_⟩
      have h1 : u • D₀ g' = f := by
        change u • D₀ (((u⁻¹ : ℤˣ) : ℤ) • g) = f
        rw [map_zsmul, hg]
        exact smul_inv_smul u f
      exact h1
  -- closed local functionals on `F_1`
  let Kd : AddSubgroup (LocDual T (B.F.X 1)) :=
    { carrier := {ζ | ∀ y : B.F.X 2, (ζ : Dual (B.F.X 1)) ((B.F.d 2 1).hom y) = 0}
      zero_mem' := fun y => rfl
      add_mem' := fun {ζ ζ'} h h' y => (congrArg₂ (· + ·) (h y) (h' y)).trans (add_zero 0)
      neg_mem' := fun {ζ} h y => (congrArg Neg.neg (h y)).trans neg_zero }
  have hKd : ∀ ζ, ζ ∈ Kd ↔ ∀ y : B.F.X 2, (ζ : Dual (B.F.X 1)) ((B.F.d 2 1).hom y) = 0 := fun ζ => Iff.rfl
  -- a local functional as an element of the dual module with coefficients in `E`
  let tE : LocDual T (B.F.X 1) →+ DMod E T (B.F.X 1) := (DMod.push c.ι).comp toD.toAddMonoidHom
  have htE : ∀ ζ x h, (tE ζ x) h = c.ι ((ζ : Dual (B.F.X 1)) (tr h • x)) := fun ζ x h => rfl
  have hιinj : Function.Injective c.ι := Function.LeftInverse.injective c.ρ_ι
  -- they are the cycles of the dual complex in degree `-1`
  have hcyc : ∀ ζ : LocDual T (B.F.X 1), D₁ (tE ζ) = 0 ↔ ζ ∈ Kd := by
    intro ζ
    rw [hKd]
    constructor
    · intro h y
      have h2 := congrArg (fun f : DMod E T (B.F.X 2) => (f y) 1) h
      change (tE ζ ((B.F.d 2 1).hom y)) 1 = 0 at h2
      rw [htE, tr_one_smul] at h2
      exact hιinj (h2.trans (map_zero c.ι).symm)
    · intro h
      refine LinearMap.ext fun y => Lat.ext fun g => ?_
      change (tE ζ ((B.F.d 2 1).hom y)) g = 0
      rw [htE, ← map_smul, h, map_zero]
  let cy : Kd →+ LinearMap.ker ((dualComplex E B.F).d (-1) (-2)).hom := AddMonoidHom.mk' (fun ζ => ⟨tE ζ.1, (hD₁ _).mpr ((hcyc ζ.1).mpr ζ.2)⟩)
    (fun ζ ζ' => Subtype.ext (map_add tE ζ.1 ζ'.1))
  refine P.selfDual_of_complex hP κ (B.F.d 2 1).hom (B.F.d 1 0).hom (B.F.d 0 (-1)).hom (B.F.d (-1) (-2)).hom (d_d_elt B.F 2 1 0) (d_d_elt B.F 1 0 (-1))
    (d_d_elt B.F 0 (-1) (-2)) (exact_elt B.F (by norm_num) (by norm_num) (B.exact_pos 1 one_pos)) (exact_elt B.F (by norm_num) (by norm_num) B.exact_zero)
    e₀ e₁ e₂ (e.toLinearMap ∘ₗ σ) (e.surjective.comp hσ) (fun z => by rw [← hσker]; exact map_eq_zero_iff e e.injective)
    Kd hKd ((e.toLinearMap ∘ₗ I.symm.toLinearMap ∘ₗ σ').toAddMonoidHom.comp cy) ?_ ?_ ?_
  · intro s
    obtain ⟨⟨f, hf⟩, h1⟩ := hσ' (I (e.symm s))
    let f' : DMod E T (B.F.X 1) := f
    have hf' : D₁ f' = 0 := (hD₁ f').mp hf
    -- the rational part of the cycle `f`
    obtain ⟨ζ, hζ⟩ := toD_surjective (M := B.F.X 1) (DMod.push c.ρ f')
    have hζ1 : tE ζ = DMod.push (c.ι.comp c.ρ) f' := by
      change DMod.push c.ι (toD ζ) = _
      rw [hζ]; exact LinearMap.ext fun x => Lat.ext fun h => rfl
    have hζK : ζ ∈ Kd := (hcyc ζ).mp (by
      rw [hζ1]
      change DMod.push (c.ι.comp c.ρ) (D₁ f') = 0
      rw [hf', map_zero])
    -- the rest is a boundary, because the homology is torsion
    obtain ⟨m, hm, htor⟩ := B.homology_torsion (-1) (e.symm s)
    obtain ⟨δ, hδ⟩ := c.exists_div m hm
    have h2 : σ' (m • ⟨f, hf⟩) = 0 := by
      rw [map_nsmul, h1, ← map_nsmul, htor, map_zero]
    obtain ⟨g, hg⟩ := (hD₀ _).mp ((hσ'ker _).mp h2)
    have hg' : D₀ g = m • f' := hg
    have h3 : D₀ (DMod.push δ g) = f' - tE ζ := by
      change DMod.push δ (D₀ g) = _
      rw [hg', map_nsmul, hζ1]
      refine LinearMap.ext fun x => Lat.ext fun h => ?_
      change m • δ ((f' x) h) = (f' x) h - c.ι (c.ρ ((f' x) h))
      exact hδ _
    have h4 : σ' (⟨f, hf⟩ - cy ⟨ζ, hζK⟩) = 0 := (hσ'ker _).mpr ((hD₀ _).mpr ⟨_, h3⟩)
    refine ⟨⟨ζ, hζK⟩, ?_⟩
    change e (I.symm (σ' (cy ⟨ζ, hζK⟩))) = s
    rw [map_sub, sub_eq_zero] at h4
    rw [← h4, h1, I.symm_apply_apply, e.apply_symm_apply]
  · intro ζ hζ
    have h1 : σ' (cy ζ) = 0 := by
      have h2 : e (I.symm (σ' (cy ζ))) = 0 := hζ
      exact (map_eq_zero_iff I.symm I.symm.injective).mp ((map_eq_zero_iff e e.injective).mp h2)
    obtain ⟨g, hg⟩ := (hD₀ _).mp ((hσ'ker _).mp h1)
    have hg' : D₀ g = tE ζ.1 := hg
    obtain ⟨η, hη⟩ := toD_surjective (M := B.F.X 0) (DMod.push c.ρ g)
    refine ⟨η, fun x => ?_⟩
    have h3 : (toD η ((B.F.d 1 0).hom x)) 1 = c.ρ ((tE ζ.1 x) 1) := by
      rw [hη, ← hg']; rfl
    rw [htE, c.ρ_ι, toD_apply, tr_one_smul, tr_one_smul] at h3
    exact h3.symm
  · intro g ζ ζ' h
    have h1 : cy ζ' = tr g • cy ζ := Subtype.ext (by
      change tE ζ'.1 = tr g • tE ζ.1
      rw [h]
      change (latMap c.ι).comp (toD (tr g • ζ.1)) = tr g • (latMap c.ι).comp (toD ζ.1)
      rw [map_smul]
      refine LinearMap.ext fun x => ?_
      change latMap c.ι (tr g • toD ζ.1 x) = tr g • latMap c.ι (toD ζ.1 x)
      rw [map_smul])
    change (e.toLinearMap ∘ₗ I.symm.toLinearMap ∘ₗ σ') (cy ζ') = tr g • (e.toLinearMap ∘ₗ I.symm.toLinearMap ∘ₗ σ') (cy ζ)
    rw [h1, map_smul]

/-- The main theorem for braided fusion complexes, for a group that is embedded as a subgroup of finite index in the translation group `G`. -/
theorem NondegBFC.dual_of_coarsening (c : Coeff E) (B : NondegBFC T E) {G S : Type*} [CommGroup G] [AddCommGroup S] [Module (MonoidAlgebra ℤ G) S]
    [Module (MonoidAlgebra ℤ T) S] (κ : Coarsening G T S) (e : B.F.homology (-1) ≃ₗ[MonoidAlgebra ℤ T] S) (P : PTheory G S) (hP : P.PlanonModular) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  have := B.homology_fg (-1)
  have : Module.Finite (MonoidAlgebra ℤ T) S := Module.Finite.equiv e
  (B.selfDual_of_coarsening c κ e P hP).constraint_group_dual hP

/-- both statements with a subgroup of finite index -/
theorem NondegBFC.dual_of_subgroup (c : Coeff E) {S : Type*} [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    (T' : Subgroup T) [T'.FiniteIndex] (B : NondegBFC T' E) (e : B.F.homology (-1) ≃+ S) (he : ∀ (g : T') (x : B.F.homology (-1)), e (tr g • x) = tr (g : T) • e x) :
    (∃ t : T', (∀ a : P.Orientation, P.η (Additive.ofMul (t : T)) ∉ a.1) ∧
      ∃ Φ : S ≃+ localDual S (t : T), ∀ (g : T') (x y : S), (Φ (tr (g : T) • x)).1 y = (Φ x).1 (tr (g : T)⁻¹ • y)) ∧
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) := by
  -- the action of `T'` on `S`
  let _ : Module (MonoidAlgebra ℤ T') S := Module.compHom S (MonoidAlgebra.mapDomainRingHom ℤ T'.subtype)
  have hres : ∀ (g : T') (x : S), tr g • x = tr (g : T) • x := fun g x => by
    change MonoidAlgebra.mapDomainRingHom ℤ T'.subtype (MonoidAlgebra.single g 1) • x = _
    rw [MonoidAlgebra.mapDomainRingHom_apply, MonoidAlgebra.mapDomain_single]; rfl
  let κ : Coarsening T T' S :=
    { ι := T'.subtype
      inj := Subtype.val_injective
      pow_mem := fun g => by
        obtain ⟨m, hm, h⟩ := T'.exists_pow_mem_of_index_ne_zero Subgroup.FiniteIndex.index_ne_zero g
        exact ⟨m, hm, ⟨_, h.2⟩, rfl⟩
      compat := hres }
  let e' : B.F.homology (-1) ≃ₗ[MonoidAlgebra ℤ T'] S := LinearEquiv.ofBijective (linOfTr e.toAddMonoidHom fun g x => (he g x).trans (hres g (e x)).symm) e.bijective
  exact ⟨B.selfDual_of_coarsening c κ e' P hP, B.dual_of_coarsening c κ e' P hP⟩

/-- **`S ≅ S^⋆` for braided fusion complexes.**  Under the hypotheses of the main theorem `NondegBFC.constraint_group_dual` (next statement) there are a translation
`t ∈ T'` that lies in none of the planes `a ∈ 𝒜`, and an isomorphism `S ≅ S^⋆` that commutes with the translations in `T'`. -/
theorem NondegBFC.selfDual {S : Type*} [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    (T' : Subgroup T) [T'.FiniteIndex] (B : NondegBFC T' RZ) (e : B.F.homology (-1) ≃+ S) (he : ∀ (g : T') (x : B.F.homology (-1)), e (tr g • x) = tr (g : T) • e x) :
    ∃ t : T', (∀ a : P.Orientation, P.η (Additive.ofMul (t : T)) ∉ a.1) ∧
      ∃ Φ : S ≃+ localDual S (t : T), ∀ (g : T') (x y : S), (Φ (tr (g : T) • x)).1 y = (Φ x).1 (tr (g : T)⁻¹ • y) :=
  let ⟨c⟩ := exists_coeffRZ
  (NondegBFC.dual_of_subgroup c P hP T' B e he).1

/-- The same for rational BFCs. -/
theorem NondegBFC.selfDual_rational {S : Type*} [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    (T' : Subgroup T) [T'.FiniteIndex] (B : NondegBFC T' QZ) (e : B.F.homology (-1) ≃+ S) (he : ∀ (g : T') (x : B.F.homology (-1)), e (tr g • x) = tr (g : T) • e x) :
    ∃ t : T', (∀ a : P.Orientation, P.η (Additive.ofMul (t : T)) ∉ a.1) ∧
      ∃ Φ : S ≃+ localDual S (t : T), ∀ (g : T') (x y : S), (Φ (tr (g : T) • x)).1 y = (Φ x).1 (tr (g : T)⁻¹ • y) :=
  (NondegBFC.dual_of_subgroup coeffQZ P hP T' B e he).1

/-- **Main theorem for braided fusion complexes (Theorem A of `solution.md`).**  Let `P` be a planon-modular p-theory with translation group `T` and
sectors `S`.  Suppose that for a subgroup `T' ⊂ T` of finite index there is a nondegenerate braided fusion complex `(F, λ)` over `ℤ[T']` and an additive
isomorphism `H_{-1}(F) ≅ S` that commutes with the translations in `T'`.  Then the set of orientations and the groups `C` and `W₁` are finite, and
`C ≅ Hom(W₁, ℚ/ℤ) ≅ W₁`.  Here `λ` has coefficients in `ℝ/ℤ`, as in [B, Definition 2.23]. -/
theorem NondegBFC.constraint_group_dual {S : Type*} [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    (T' : Subgroup T) [T'.FiniteIndex] (B : NondegBFC T' RZ) (e : B.F.homology (-1) ≃+ S) (he : ∀ (g : T') (x : B.F.homology (-1)), e (tr g • x) = tr (g : T) • e x) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  let ⟨c⟩ := exists_coeffRZ
  (NondegBFC.dual_of_subgroup c P hP T' B e he).2

/-- The same for rational BFCs, i.e. `λ` has coefficients in `ℚ/ℤ`, the convention of [B] after Section 2. -/
theorem NondegBFC.constraint_group_dual_rational {S : Type*} [AddCommGroup S] [Module (MonoidAlgebra ℤ T) S] (P : PTheory T S) (hP : P.PlanonModular)
    (T' : Subgroup T) [T'.FiniteIndex] (B : NondegBFC T' QZ) (e : B.F.homology (-1) ≃+ S) (he : ∀ (g : T') (x : B.F.homology (-1)), e (tr g • x) = tr (g : T) • e x) :
    Finite P.Orientation ∧ Finite P.C ∧ Finite P.W₁ ∧ Nonempty (P.C ≃+ (P.W₁ →+ QZ)) ∧ Nonempty (P.C ≃+ P.W₁) :=
  (NondegBFC.dual_of_subgroup coeffQZ P hP T' B e he).2

end PC4933
