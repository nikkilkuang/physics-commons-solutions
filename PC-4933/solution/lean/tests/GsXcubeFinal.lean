import GsEveryCode
import XcubeFinal
import GroundStateCss

/-!
R22, test 7: the last theorem of `GroundState.lean` (Corollary A1 with a unique ground state) applied to the X-cube code: all its hypotheses hold, with nonzero groups.
-/

open PC4933 ComplexConjugate Module R11.Ex

noncomputable section

namespace R22

/-- all hypotheses of `PauliCode.constraint_group_dual_of_groundState` hold for the `ℤ_n` X-cube code with its own planon braiding, and `W₁ ≅ ℤ_n³` -/
theorem xcube_hypotheses (n : ℕ) [NeZero n] : ∃ (h : ∃! φ : GS.Tw (GS.βc (XC.code n) (XC.css n)) →ₗ[ℂ] ℂ, (GS.cssStab (XC.code n) (XC.css n)).IsGroundState φ)
    (P : PTheory T3 (PauliCode.ofUniqueGroundState (XC.code n).ω₀ (XC.code n).alt (XC.code n).nondeg (XC.code n).L (GS.cssSystem (XC.code n) (XC.css n)) (GS.cssStab (XC.code n) (XC.css n)) h).Sectors),
    P.PlanonModular ∧ Nonempty (P.W₁ ≃+ ZMod n × ZMod n × ZMod n) := by
  obtain ⟨e, hP, hW, -⟩ := XC.xcube_code_satisfies_all n
  exact ⟨GS.css_unique_groundState _ _, _, hP, hW⟩

/-- ... so the theorem gives `C ≅ ℤ_n³` -/
theorem xcube_conclusion (n : ℕ) [NeZero n] : ∃ (h : ∃! φ : GS.Tw (GS.βc (XC.code n) (XC.css n)) →ₗ[ℂ] ℂ, (GS.cssStab (XC.code n) (XC.css n)).IsGroundState φ)
    (P : PTheory T3 (PauliCode.ofUniqueGroundState (XC.code n).ω₀ (XC.code n).alt (XC.code n).nondeg (XC.code n).L (GS.cssSystem (XC.code n) (XC.css n)) (GS.cssStab (XC.code n) (XC.css n)) h).Sectors),
    P.PlanonModular ∧ Nonempty (P.C ≃+ ZMod n × ZMod n × ZMod n) := by
  obtain ⟨h, P, hP, ⟨f⟩⟩ := xcube_hypotheses n
  have : Finite (XC.Cell n) := inferInstance
  obtain ⟨-, -, -, -, ⟨g⟩⟩ := PauliCode.constraint_group_dual_of_groundState (XC.code n).ω₀ (XC.code n).alt (XC.code n).nondeg (XC.code n).L (GS.cssSystem (XC.code n) (XC.css n))
    (GS.cssStab (XC.code n) (XC.css n)) h P hP
  exact ⟨h, P, hP, ⟨g.trans f⟩⟩

end R22

#print axioms R22.xcube_hypotheses
#print axioms R22.xcube_conclusion
