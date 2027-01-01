import Ey3
/-! Non-vacuity, part 4: the sectors of the code of `Ex3.lean` are layers of toric codes, so statement 2 of `Check.lean` is not vacuous -/
open PC4933 Module
noncomputable section
namespace Ey

/-! ### the range of `syn2` is the kernel of the sum over the fibres of `kap` -/

theorem fib_syn2 (v : Lat T V) : fib kap (syn2 v) = 0 := by
  let v1 : Lat T F2 := latMap (AddMonoidHom.fst F2 F2) v
  let v2 : Lat T F2 := latMap (AddMonoidHom.snd F2 F2) v
  have h : syn2 v = (v2 + tr (x * y)⁻¹ • v2) + (tr x⁻¹ • v1 + tr y⁻¹ • v1) := by
    change (1 + tr (x * y)⁻¹ : MonoidAlgebra ℤ T) • v2 + (tr x⁻¹ + tr y⁻¹ : MonoidAlgebra ℤ T) • v1 = _
    rw [add_smul, add_smul, one_smul]
  refine Finsupp.ext fun c => ?_
  have e1 : fib kap (tr (x * y)⁻¹ • v2) c = fib kap v2 c := by
    have := fib_tr kap kap_mul (x * y)⁻¹ v2 c
    rwa [show kap (x * y)⁻¹ = 0 by decide, zero_add] at this
  have e2 : fib kap (tr x⁻¹ • v1) c = fib kap v1 (u + c) := by
    have := fib_tr kap kap_mul x⁻¹ v1 (u + c)
    rwa [show kap x⁻¹ = u by decide, ← add_assoc, u_u, zero_add] at this
  have e3 : fib kap (tr y⁻¹ • v1) c = fib kap v1 (u + c) := by
    have := fib_tr kap kap_mul y⁻¹ v1 (u + c)
    rwa [show kap y⁻¹ = u by decide, ← add_assoc, u_u, zero_add] at this
  rw [h, (fib kap).map_add, (fib kap).map_add, (fib kap).map_add]
  change (fib kap v2 c + fib kap (tr (x * y)⁻¹ • v2) c) + (fib kap (tr x⁻¹ • v1) c + fib kap (tr y⁻¹ • v1) c) = 0
  rw [e1, e2, e3, two_eq, two_eq, add_zero]

theorem neg_eq' (a : Lat T F2) : -a = a := Lat.ext fun g => CharTwo.neg_eq (a g)

theorem latMap_sg (φ : F2 →+ V) (g : T) (a : F2) : latMap φ (sg g a : Lat T F2) = sg g (φ a) := Finsupp.mapRange_single (hf := map_zero φ)

theorem good1 : h1 ∈ good (LinearMap.range syn2) := by
  intro f
  refine ⟨latMap (AddMonoidHom.inr F2 F2) (tr h1 • f), Lat.ext fun g => ?_⟩
  rw [syn2_apply, sub_eq_add_neg, neg_eq', Lat.add_apply]
  simp only [latMap_apply, Lat.tr_smul_apply]
  change (f (h1⁻¹ * g) + f (h1⁻¹ * (x * y * g))) + (0 + 0) = _
  rw [add_zero, add_zero, show h1⁻¹ * (x * y * g) = g from inv_mul_cancel_left (x * y) g]

theorem good2 : h2 ∈ good (LinearMap.range syn2) := by
  intro f
  refine ⟨latMap (AddMonoidHom.inl F2 F2) (tr y • f), Lat.ext fun g => ?_⟩
  rw [syn2_apply, sub_eq_add_neg, neg_eq', Lat.add_apply]
  simp only [latMap_apply, Lat.tr_smul_apply]
  change (0 + 0) + (f (y⁻¹ * (x * g)) + f (y⁻¹ * (y * g))) = _
  rw [add_zero, zero_add, inv_mul_cancel_left, show y⁻¹ * (x * g) = h2⁻¹ * g by
    change _ = (y * x⁻¹)⁻¹ * g
    rw [mul_inv, inv_inv, mul_assoc]]

theorem mem_range_syn2 {f : Lat T F2} (hf : fib kap f = 0) : f ∈ LinearMap.range syn2 := by
  refine mem_of_fib _ kap (fun g g' hg f => ?_) f hf
  have a1 : (((cd 0 g + cd 1 g : ℤ) : ZMod 2)) = ((cd 0 g' + cd 1 g' : ℤ) : ZMod 2) := congrArg Prod.fst hg
  have a2 : cd 2 g = cd 2 g' := congrArg Prod.snd hg
  obtain ⟨k, hk⟩ : (2 : ℤ) ∣ (cd 0 g' + cd 1 g') - (cd 0 g + cd 1 g) := by
    exact_mod_cast (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ 2).mp a1
  -- `g g'⁻¹ = h₁ ^ i h₂ ^ j`
  have e : g * g'⁻¹ = h1 ^ (-k) * h2 ^ (cd 1 g - cd 1 g' + k) := by
    refine T_ext ?_ ?_ ?_
    · rw [cd_mul, cd_mul, cd_inv, cd_zpow, cd_zpow, cd_h1.1, cd_h2.1]; linarith
    · rw [cd_mul, cd_mul, cd_inv, cd_zpow, cd_zpow, cd_h1.2.1, cd_h2.2.1]; ring
    · rw [cd_mul, cd_mul, cd_inv, cd_zpow, cd_zpow, cd_h1.2.2, cd_h2.2.2, a2]; ring
  rw [e]
  exact (good _).mul_mem ((good _).zpow_mem good1 _) ((good _).zpow_mem good2 _) f

theorem M_injective : Function.Injective M := by
  rw [injective_iff_map_eq_zero]
  intro c hc
  refine inv_zero (w := x * y) ⟨0, by decide⟩ (Lat.ext fun g => ?_)
  have h1 := congrArg (fun f : Lat T V => (f g).1) hc
  simp only [M_apply] at h1
  have h2 : c g + c ((x * y)⁻¹ * g) = 0 := h1
  rw [Lat.tr_smul_apply]
  rw [eq_neg_of_add_eq_zero_left h2]; exact (CharTwo.neg_eq _).symm

end Ey
