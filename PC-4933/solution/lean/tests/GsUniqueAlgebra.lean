import GsPhases
import Mathlib.Algebra.Star.StarAlgHom
import Mathlib.Algebra.Group.Subgroup.Basic

/-!
R22, test 6: no condition is missing in `PauliSystem`.  Two systems with the same commutation form are isomorphic: there is an isomorphism of `*`-algebras that maps every Pauli operator of the first to a
multiple (by a phase) of the same Pauli operator of the second.  So `PauliSystem ω A` determines the `*`-algebra `A` with its Pauli operators completely.
-/

open PC4933 ComplexConjugate Module

noncomputable section

set_option linter.unusedSectionVars false

namespace R22

variable {P : Type*} [AddCommGroup P] {ω : P → P → QZ} {A A' : Type*} [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] [Ring A'] [StarRing A'] [Algebra ℂ A'] [StarModule ℂ A']
  (𝒲 : PauliSystem ω A) (𝒲' : PauliSystem ω A')

theorem inv_form (u : Aˣ) (x : RZ) (p : P) (hu : (u : A) = exR x • 𝒲.W p) : ∃ x' : RZ, ((u⁻¹ : Aˣ) : A) = exR x' • 𝒲.W (-p) := by
  obtain ⟨z, hz, h⟩ := 𝒲.mul p (-p)
  obtain ⟨w, rfl⟩ := exR_surj hz
  obtain ⟨z', hz', h'⟩ := W_zero 𝒲
  obtain ⟨w', rfl⟩ := exR_surj hz'
  refine ⟨-x - w - w', ?_⟩
  have h1 : (u : A) * (exR (-x - w - w') • 𝒲.W (-p)) = 1 := by
    rw [hu, smul_mul_assoc, mul_smul_comm, h, add_neg_cancel, h', smul_smul, smul_smul, smul_smul, ← exR_add, ← exR_add, ← exR_add,
      show x + (-x - w - w') + w + w' = 0 by abel, exR_zero, one_smul]
  exact Units.inv_eq_of_mul_eq_one_right h1

/-- pairs of units over the same Pauli operator -/
def Pairs : Subgroup (Aˣ × A'ˣ) where
  carrier := {u | ∃ (x y : RZ) (p : P), (u.1 : A) = exR x • 𝒲.W p ∧ (u.2 : A') = exR y • 𝒲'.W p}
  one_mem' := by
    obtain ⟨z, hz, h⟩ := W_zero 𝒲
    obtain ⟨z', hz', h'⟩ := W_zero 𝒲'
    obtain ⟨x, rfl⟩ := exR_surj hz
    obtain ⟨y, rfl⟩ := exR_surj hz'
    exact ⟨-x, -y, 0, by rw [h, smul_smul, exR_neg_mul, one_smul]; rfl, by rw [h', smul_smul, exR_neg_mul, one_smul]; rfl⟩
  mul_mem' := by
    rintro u v ⟨x, y, p, hu, hu'⟩ ⟨x₂, y₂, q, hv, hv'⟩
    obtain ⟨z, hz, h⟩ := 𝒲.mul p q
    obtain ⟨z', hz', h'⟩ := 𝒲'.mul p q
    obtain ⟨w, rfl⟩ := exR_surj hz
    obtain ⟨w', rfl⟩ := exR_surj hz'
    refine ⟨x + x₂ + w, y + y₂ + w', p + q, ?_, ?_⟩
    · rw [Prod.fst_mul, Units.val_mul, hu, hv, smul_mul_assoc, mul_smul_comm, h, smul_smul, smul_smul, exR_add, exR_add, mul_assoc]
    · rw [Prod.snd_mul, Units.val_mul, hu', hv', smul_mul_assoc, mul_smul_comm, h', smul_smul, smul_smul, exR_add, exR_add, mul_assoc]
  inv_mem' := by
    rintro u ⟨x, y, p, hu, hu'⟩
    obtain ⟨x', h⟩ := inv_form 𝒲 u.1 x p hu
    obtain ⟨y', h'⟩ := inv_form 𝒲' u.2 y p hu'
    exact ⟨x', y', -p, h, h'⟩

/-- the multiple `exp(2πi x)` of `1` as a unit -/
def scal (B : Type*) [Ring B] [Algebra ℂ B] (x : RZ) : Bˣ :=
  ⟨exR x • 1, exR (-x) • 1, by rw [smul_mul_smul_comm, exR_mul_neg, one_mul, one_smul], by rw [smul_mul_smul_comm, exR_neg_mul, one_mul, one_smul]⟩

theorem scal_add (B : Type*) [Ring B] [Algebra ℂ B] (x y : RZ) : scal B (x + y) = scal B x * scal B y := Units.ext (by
  change exR (x + y) • (1 : B) = (exR x • 1) * (exR y • 1)
  rw [smul_mul_smul_comm, one_mul, exR_add])

theorem scal_val_mul (B : Type*) [Ring B] [Algebra ℂ B] (x : RZ) (b : B) : (scal B x : B) * b = exR x • b := by
  change (exR x • (1 : B)) * b = _
  rw [smul_mul_assoc, one_mul]

theorem scal_mem (x y : RZ) : ((scal A x, scal A' y) : Aˣ × A'ˣ) ∈ Pairs 𝒲 𝒲' := by
  obtain ⟨z, hz, h⟩ := W_zero 𝒲
  obtain ⟨z', hz', h'⟩ := W_zero 𝒲'
  obtain ⟨w, rfl⟩ := exR_surj hz
  obtain ⟨w', rfl⟩ := exR_surj hz'
  refine ⟨x - w, y - w', 0, ?_, ?_⟩
  · change exR x • (1 : A) = _; rw [h, smul_smul, ← exR_add, sub_add_cancel]
  · change exR y • (1 : A') = _; rw [h', smul_smul, ← exR_add, sub_add_cancel]

/-- there are phases `c(p)` with which the two systems have the same multiplication table -/
theorem exists_gauge : ∃ c : P → RZ, ∀ p q, ∃ z : RZ, 𝒲.W p * 𝒲.W q = exR z • 𝒲.W (p + q) ∧
    (exR (c p) • 𝒲'.W p) * (exR (c q) • 𝒲'.W q) = exR z • (exR (c (p + q)) • 𝒲'.W (p + q)) := by
  let c : RZ × RZ → Pairs 𝒲 𝒲' := fun x => ⟨(scal A x.1, scal A' x.2), scal_mem 𝒲 𝒲' x.1 x.2⟩
  have hc : ∀ x y, c (x + y) = c x * c y := fun x y => Subtype.ext (Prod.ext (scal_add A _ _) (scal_add A' _ _))
  have hcm : ∀ (x : RZ × RZ) (u : Pairs 𝒲 𝒲'), c x * u = u * c x := fun x u => Subtype.ext (Prod.ext
    (Units.ext (by
      change (scal A x.1 : A) * (u.1.1 : A) = (u.1.1 : A) * (exR x.1 • (1 : A))
      rw [scal_val_mul, mul_smul_comm, mul_one]))
    (Units.ext (by
      change (scal A' x.2 : A') * (u.1.2 : A') = (u.1.2 : A') * (exR x.2 • (1 : A'))
      rw [scal_val_mul, mul_smul_comm, mul_one])))
  -- the diagonal multiples of `1`; they contain all commutators
  let D : Subgroup (Pairs 𝒲 𝒲') :=
    { carrier := {u | ∃ x : RZ, u = c (x, x)}
      one_mem' := ⟨0, Subtype.ext (Prod.ext (Units.ext (by change (1 : A) = exR 0 • 1; rw [exR_zero, one_smul])) (Units.ext (by change (1 : A') = exR 0 • 1; rw [exR_zero, one_smul])))⟩
      mul_mem' := by
        rintro u v ⟨x, rfl⟩ ⟨y, rfl⟩
        exact ⟨x + y, (hc (x, x) (y, y)).symm⟩
      inv_mem' := by
        rintro u ⟨x, rfl⟩
        refine ⟨-x, inv_eq_of_mul_eq_one_right ?_⟩
        rw [← hc, show ((x, x) + (-x, -x) : RZ × RZ) = (0, 0) from Prod.ext (add_neg_cancel x) (add_neg_cancel x)]
        exact Subtype.ext (Prod.ext (Units.ext (by change exR 0 • (1 : A) = 1; rw [exR_zero, one_smul])) (Units.ext (by change exR 0 • (1 : A') = 1; rw [exR_zero, one_smul]))) }
  have hDn : D.Normal := ⟨by
    rintro u ⟨x, rfl⟩ g
    exact ⟨x, by rw [← hcm, mul_inv_cancel_right]⟩⟩
  -- commutators
  have hcomm : ∀ u v : Pairs 𝒲 𝒲', ∃ x : RZ, u * v = c (x, x) * (v * u) := by
    rintro ⟨⟨u, u'⟩, x, y, p, hu, hu'⟩ ⟨⟨v, v'⟩, x₂, y₂, q, hv, hv'⟩
    have hn : ‖ex (ω p q)‖ = 1 := by
      generalize ω p q = a
      induction a using QuotientAddGroup.induction_on with
      | H q =>
        rw [ex_coe, show (2 * Real.pi * Complex.I * (q : ℂ) : ℂ) = ((2 * Real.pi * q : ℝ) : ℂ) * Complex.I by push_cast; ring]
        exact Complex.norm_exp_ofReal_mul_I _
    obtain ⟨e, he⟩ := exR_surj hn
    refine ⟨e, Subtype.ext (Prod.ext (Units.ext ?_) (Units.ext ?_))⟩
    · change (u : A) * v = (scal A e : A) * (v * u)
      replace hu : (u : A) = _ := hu
      replace hv : (v : A) = _ := hv
      rw [scal_val_mul, he, hu, hv, smul_mul_assoc, mul_smul_comm, 𝒲.comm p q, smul_mul_assoc, mul_smul_comm, smul_comm (ex _), smul_comm (ex _), smul_comm (exR x)]
    · change (u' : A') * v' = (scal A' e : A') * (v' * u')
      replace hu' : (u' : A') = _ := hu'
      replace hv' : (v' : A') = _ := hv'
      rw [scal_val_mul, he, hu', hv', smul_mul_assoc, mul_smul_comm, 𝒲'.comm p q, smul_mul_assoc, mul_smul_comm, smul_comm (ex _), smul_comm (ex _), smul_comm (exR y)]
  let _ : CommGroup (Pairs 𝒲 𝒲' ⧸ D) := { (inferInstance : Group (Pairs 𝒲 𝒲' ⧸ D)) with
    mul_comm := fun a b => by
      induction a using QuotientGroup.induction_on with
      | H u => induction b using QuotientGroup.induction_on with
        | H v =>
          obtain ⟨x, hx⟩ := hcomm u v
          change (QuotientGroup.mk (u * v) : Pairs 𝒲 𝒲' ⧸ D) = QuotientGroup.mk (v * u)
          rw [hx]
          change (QuotientGroup.mk (c (x, x)) : Pairs 𝒲 𝒲' ⧸ D) * QuotientGroup.mk (v * u) = _
          rw [(QuotientGroup.eq_one_iff (N := D) (c (x, x))).mpr ⟨x, rfl⟩, one_mul] }
  let i : RZ →+ Additive (Pairs 𝒲 𝒲' ⧸ D) := AddMonoidHom.mk' (fun x => Additive.ofMul (QuotientGroup.mk (c (x, 0)))) (fun x y => by
    have : ((x + y, 0) : RZ × RZ) = (x, 0) + (y, 0) := Prod.ext rfl (add_zero 0).symm
    rw [this, hc]; rfl)
  have hA' : (1 : A') ≠ 0 := fun h => W_ne_zero 𝒲' 0 (by rw [← one_mul (𝒲'.W 0), h, zero_mul])
  have hA : (1 : A) ≠ 0 := fun h => W_ne_zero 𝒲 0 (by rw [← one_mul (𝒲.W 0), h, zero_mul])
  have hi : Function.Injective i := (injective_iff_map_eq_zero i).mpr fun x hx => by
    obtain ⟨y, hy⟩ := (QuotientGroup.eq_one_iff (c (x, 0))).mp hx
    have h1 : exR x • (1 : A) = exR y • 1 := congrArg (fun u : Pairs 𝒲 𝒲' => ((u.1.1 : Aˣ) : A)) hy
    have h2 : exR 0 • (1 : A') = exR y • 1 := congrArg (fun u : Pairs 𝒲 𝒲' => ((u.1.2 : A'ˣ) : A')) hy
    have h3 := smul_left_injective ℂ hA h1
    have h4 := smul_left_injective ℂ hA' h2
    change exR x = exR y at h3
    change exR 0 = exR y at h4
    exact exR_eq_one (by rw [h3, ← h4, exR_zero])
  have : IsDivisibleBy RZ ℕ := ⟨fun a {n} hn => by
    induction a using QuotientAddGroup.induction_on with
    | H q =>
      refine ⟨((q / n : ℝ) : RZ), ?_⟩
      change ((n • (q / n) : ℝ) : RZ) = (q : RZ)
      congr 1
      rw [nsmul_eq_mul]; field_simp⟩
  obtain ⟨r, hr⟩ := (Module.Baer.of_isDivisibleBy RZ).extension_property_addMonoidHom i hi (AddMonoidHom.id RZ)
  let ρ : Pairs 𝒲 𝒲' → RZ := fun u => r (Additive.ofMul (QuotientGroup.mk u))
  have hρ : ∀ u v, ρ (u * v) = ρ u + ρ v := fun u v => map_add r (Additive.ofMul (QuotientGroup.mk u)) (Additive.ofMul (QuotientGroup.mk v))
  have hρ1 : ∀ x, ρ (c (x, 0)) = x := fun x => DFunLike.congr_fun hr x
  have hρD : ∀ x, ρ (c (x, x)) = 0 := fun x => by
    have h1 : (QuotientGroup.mk (c (x, x)) : Pairs 𝒲 𝒲' ⧸ D) = 1 := (QuotientGroup.eq_one_iff (N := D) (c (x, x))).mpr ⟨x, rfl⟩
    change r (Additive.ofMul (QuotientGroup.mk (c (x, x)))) = 0
    rw [h1]; exact map_zero r
  have hρ2 : ∀ x y, ρ (c (x, y)) = x - y := fun x y => by
    have : ((x, y) : RZ × RZ) = (x - y, 0) + (y, y) := Prod.ext (sub_add_cancel x y).symm (zero_add y).symm
    rw [this, hc, hρ, hρ1, hρD, add_zero]
  let w : P → Pairs 𝒲 𝒲' := fun p => ⟨(⟨𝒲.W p, star (𝒲.W p), 𝒲.mul_star_self _, 𝒲.star_mul_self _⟩, ⟨𝒲'.W p, star (𝒲'.W p), 𝒲'.mul_star_self _, 𝒲'.star_mul_self _⟩), 0, 0, p,
    by rw [exR_zero, one_smul], by rw [exR_zero, one_smul]⟩
  refine ⟨fun p => ρ (w p), fun p q => ?_⟩
  obtain ⟨z, hz, h⟩ := 𝒲.mul p q
  obtain ⟨z', hz', h'⟩ := 𝒲'.mul p q
  obtain ⟨x, rfl⟩ := exR_surj hz
  obtain ⟨y, rfl⟩ := exR_surj hz'
  refine ⟨x, h, ?_⟩
  have h1 : w p * w q = c (x, y) * w (p + q) := Subtype.ext (Prod.ext (Units.ext (h.trans (scal_val_mul A x _).symm)) (Units.ext (h'.trans (scal_val_mul A' y _).symm)))
  have h2 := congrArg ρ h1
  rw [hρ, hρ, hρ2] at h2
  rw [smul_mul_assoc, mul_smul_comm, h', smul_smul, smul_smul, smul_smul, ← exR_add, ← exR_add, ← exR_add]
  congr 2
  rw [h2]; abel

/-- **Two `PauliSystem`s with the same form are isomorphic as `*`-algebras**, by a map that changes the Pauli operators only by phases.  So no condition is missing. -/
theorem system_unique : ∃ (c : P → ℂ) (_ : ∀ p, ‖c p‖ = 1) (f : A ≃⋆ₐ[ℂ] A'), ∀ p, f (𝒲.W p) = c p • 𝒲'.W p := by
  obtain ⟨c, hc⟩ := exists_gauge 𝒲 𝒲'
  let f : A →ₗ[ℂ] A' := 𝒲.basis.constr ℂ fun p => exR (c p) • 𝒲'.W p
  let g : A' →ₗ[ℂ] A := 𝒲'.basis.constr ℂ fun p => exR (-(c p)) • 𝒲.W p
  have hf : ∀ p, f (𝒲.W p) = exR (c p) • 𝒲'.W p := fun p => by rw [← 𝒲.basis_apply]; exact Basis.constr_basis _ _ _ _
  have hg : ∀ p, g (𝒲'.W p) = exR (-(c p)) • 𝒲.W p := fun p => by rw [← 𝒲'.basis_apply]; exact Basis.constr_basis _ _ _ _
  have hgf : g ∘ₗ f = LinearMap.id := 𝒲.basis.ext fun p => by
    rw [𝒲.basis_apply, LinearMap.comp_apply, hf, map_smul, hg, smul_smul, exR_mul_neg, one_smul]; rfl
  have hfg : f ∘ₗ g = LinearMap.id := 𝒲'.basis.ext fun p => by
    rw [𝒲'.basis_apply, LinearMap.comp_apply, hg, map_smul, hf, smul_smul, exR_neg_mul, one_smul]; rfl
  have hmul : ∀ a b, f (a * b) = f a * f b := by
    have h : (LinearMap.mul ℂ A).compr₂ f = (LinearMap.mul ℂ A').compl₁₂ f f := 𝒲.basis.ext fun p => 𝒲.basis.ext fun q => by
      change f (𝒲.basis p * 𝒲.basis q) = f (𝒲.basis p) * f (𝒲.basis q)
      obtain ⟨z, h1, h2⟩ := hc p q
      rw [𝒲.basis_apply, 𝒲.basis_apply, h1, map_smul, hf, hf, hf, h2]
    exact fun a b => LinearMap.congr_fun (LinearMap.congr_fun h a) b
  have hone : f 1 = 1 := by
    have h1 : f 1 * f (𝒲.W 0) = f (𝒲.W 0) := by rw [← hmul, one_mul]
    have h2 : f (𝒲.W 0) * (exR (-(c 0)) • star (𝒲'.W 0)) = 1 := by rw [hf, smul_mul_smul_comm, exR_mul_neg, 𝒲'.mul_star_self, one_smul]
    calc f 1 = f 1 * (f (𝒲.W 0) * (exR (-(c 0)) • star (𝒲'.W 0))) := by rw [h2, mul_one]
      _ = 1 := by rw [← mul_assoc, h1, h2]
  have hstar : ∀ a, f (star a) = star (f a) := by
    intro a
    have ha : a ∈ Submodule.span ℂ (Set.range 𝒲.W) := 𝒲.span trivial
    induction ha using Submodule.span_induction with
    | mem a ha =>
      obtain ⟨p, rfl⟩ := ha
      have h1 : star (f (𝒲.W p)) * f (𝒲.W p) = 1 := by rw [hf]; exact PauliSystem.star_smul_mul (norm_exR _) (𝒲'.star_mul_self p)
      have h2 : f (𝒲.W p) * f (star (𝒲.W p)) = 1 := by rw [← hmul, 𝒲.mul_star_self, hone]
      calc f (star (𝒲.W p)) = star (f (𝒲.W p)) * f (𝒲.W p) * f (star (𝒲.W p)) := by rw [h1, one_mul]
        _ = star (f (𝒲.W p)) := by rw [mul_assoc, h2, mul_one]
    | zero => rw [star_zero, map_zero, star_zero]
    | add a b _ _ h1 h2 => rw [star_add, map_add, map_add, star_add, h1, h2]
    | smul z a _ h1 => rw [star_smul, map_smul, map_smul, star_smul, h1]
  refine ⟨fun p => exR (c p), fun p => norm_exR _, StarAlgEquiv.ofBijective (R := ℂ) (A := A) (B := A')
    ({ toFun := f, map_one' := hone, map_mul' := hmul, map_zero' := map_zero f, map_add' := map_add f, commutes' := fun z => by
        rw [Algebra.algebraMap_eq_smul_one, map_smul, hone, ← Algebra.algebraMap_eq_smul_one], map_star' := hstar } : A →⋆ₐ[ℂ] A')
      ⟨Function.LeftInverse.injective (g := g) fun a => LinearMap.congr_fun hgf a, Function.RightInverse.surjective (g := g) fun a => LinearMap.congr_fun hfg a⟩, hf⟩

end R22

#print axioms R22.exists_gauge
#print axioms R22.system_unique
