import Ey5
import Ex2
/-! Non-vacuity, part 6: statement 3 of `Check.lean` is not vacuous, for `ℝ/ℤ` and `ℚ/ℤ` -/
open PC4933 Module CategoryTheory
noncomputable section
namespace Ey

abbrev T0 := Ex.T

/-- the class of a syndrome in `H_{-1}(F)` -/
theorem exists_cl : ∃ cl : Lat T F2 →ₗ[MonoidAlgebra ℤ T] FF.homology (-1), Function.Surjective cl ∧ ∀ d, cl d = 0 ↔ fib kap d = 0 := by
  obtain ⟨σ, hσ, h⟩ := homology_elt FF (a := 0) (b := -1) (c := -2) rfl rfl
  have hz : ∀ d : Lat T F2, (FF.d (-1) (-2)).hom d = 0 := fun d => rfl
  let j : Lat T F2 →ₗ[MonoidAlgebra ℤ T] LinearMap.ker (FF.d (-1) (-2)).hom :=
    { toFun := fun d => ⟨d, hz d⟩, map_add' := fun _ _ => rfl, map_smul' := fun _ _ => rfl }
  refine ⟨σ ∘ₗ j, hσ.comp fun z => ⟨z.1, rfl⟩, fun d => ?_⟩
  have h1 : (σ ∘ₗ j) d = 0 ↔ ∃ x : FF.X 0, (FF.d 0 (-1)).hom x = d := h (j d)
  rw [h1, FF_d0m]
  constructor
  · rintro ⟨v, hv⟩
    have h2 : syn2 v = d := hv
    rw [← h2]; exact fib_syn2 v
  · intro hd
    obtain ⟨v, hv⟩ := mem_range_syn2 hd
    exact ⟨v, hv⟩

/-- the module of sectors with the action of the whole translation group -/
abbrev Sec := FF.homology (-1)
def toTop : T0 →* T := (Subgroup.topEquiv (G := T0)).symm.toMonoidHom
instance modSec : Module (MonoidAlgebra ℤ T0) Sec := Module.compHom Sec (MonoidAlgebra.mapDomainRingHom ℤ toTop)
theorem tr0_smul (g : T0) (x : Sec) : tr g • x = tr (toTop g) • x := by
  change MonoidAlgebra.mapDomainRingHom ℤ toTop (MonoidAlgebra.single g 1) • x = _
  rw [MonoidAlgebra.mapDomainRingHom_apply, MonoidAlgebra.mapDomain_single]; rfl

theorem exists_layers : Nonempty (Ex.Layers Sec) := by
  obtain ⟨cl, hs, h0⟩ := exists_cl
  let qq : Sec →+ (Ex.G →₀ F2) := AddMonoidHom.liftOfSurjective cl.toAddMonoidHom hs ⟨fib kap, fun d hd => (h0 d).mp hd⟩
  have hq : ∀ d, qq (cl d) = fib kap d := fun d =>
    AddMonoidHom.liftOfRightInverse_comp_apply cl.toAddMonoidHom _ (Function.rightInverse_surjInv hs) ⟨fib kap, fun d hd => (h0 d).mp hd⟩ d
  refine ⟨⟨qq, ?_, ?_, cl (sg 1 1), ?_⟩⟩
  · rw [injective_iff_map_eq_zero]
    intro s hs0
    obtain ⟨d, rfl⟩ := hs s
    rw [hq] at hs0
    exact (h0 d).mpr hs0
  · intro g s c
    obtain ⟨d, rfl⟩ := hs s
    rw [tr0_smul, ← map_smul, hq, hq]
    exact fib_tr kap kap_mul (toTop g) d c
  · rw [hq, fib_sg]; rfl

/-- **The hypotheses of statement 3 can be satisfied with a nonzero module of sectors, for every admissible coefficient group.** -/
theorem statement3_not_vacuous_aux {E : Type} [AddCommGroup E] (cf : Coeff E) :
    ∃ (S : Type) (_ : AddCommGroup S) (_ : Module (MonoidAlgebra ℤ T0) S) (P : PTheory T0 S) (T' : Subgroup T0) (_ : T'.FiniteIndex) (B : NondegBFC T' E)
      (e : B.F.homology (-1) ≃+ S), P.PlanonModular ∧ (∀ (g : T') (x : B.F.homology (-1)), e (tr g • x) = tr (g : T0) • e x) ∧ Nontrivial S := by
  obtain ⟨D⟩ := exists_layers
  exact ⟨Sec, inferInstance, modSec, D.pTheory, ⊤, inferInstance, bfc cf, AddEquiv.refl _, D.planonModular, fun g x => (tr0_smul (g : T0) x).symm, ⟨⟨D.e₀, 0, D.nontrivial⟩⟩⟩

theorem statement3_not_vacuous_real :
    ∃ (S : Type) (_ : AddCommGroup S) (_ : Module (MonoidAlgebra ℤ T0) S) (P : PTheory T0 S) (T' : Subgroup T0) (_ : T'.FiniteIndex) (B : NondegBFC T' RZ)
      (e : B.F.homology (-1) ≃+ S), P.PlanonModular ∧ (∀ (g : T') (x : B.F.homology (-1)), e (tr g • x) = tr (g : T0) • e x) ∧ Nontrivial S :=
  let ⟨c⟩ := exists_coeffRZ
  statement3_not_vacuous_aux c

theorem statement3_not_vacuous_rational :
    ∃ (S : Type) (_ : AddCommGroup S) (_ : Module (MonoidAlgebra ℤ T0) S) (P : PTheory T0 S) (T' : Subgroup T0) (_ : T'.FiniteIndex) (B : NondegBFC T' QZ)
      (e : B.F.homology (-1) ≃+ S), P.PlanonModular ∧ (∀ (g : T') (x : B.F.homology (-1)), e (tr g • x) = tr (g : T0) • e x) ∧ Nontrivial S :=
  statement3_not_vacuous_aux coeffQZ

#print axioms statement3_not_vacuous_real
#print axioms statement3_not_vacuous_rational

end Ey
