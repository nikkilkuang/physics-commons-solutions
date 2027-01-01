import Ex3
/-! Non-vacuity, part 4: the sectors of the code of `Ex3.lean` are layers of toric codes, so statement 2 of `Check.lean` is not vacuous -/
open PC4933 Module
noncomputable section
namespace Ex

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

/-! ### functionals on the stabilizer group -/

theorem M_injective : Function.Injective M := by
  rw [injective_iff_map_eq_zero]
  intro c hc
  refine inv_zero (w := x * y) ⟨0, by decide⟩ (Lat.ext fun g => ?_)
  have h1 := congrArg (fun f : Lat T V => (f g).1) hc
  simp only [M_apply] at h1
  have h2 : c g + c ((x * y)⁻¹ * g) = 0 := h1
  rw [Lat.tr_smul_apply]
  rw [eq_neg_of_add_eq_zero_left h2]; exact (CharTwo.neg_eq _).symm

/-- stabilizers are configurations of plaquettes -/
def eL : Lat T F2 ≃ₗ[MonoidAlgebra ℤ T] code.L := LinearEquiv.ofInjective M M_injective
theorem eL_coe (c : Lat T F2) : ((eL c : code.L) : Lat T V) = M c := rfl

/-- the functional on the stabilizers with syndrome `d` -/
def Th : Lat T F2 →ₗ[MonoidAlgebra ℤ T] LocDual T code.L :=
  linOfTr (AddMonoidHom.mk' (fun d => ⟨toDual (AddMonoidHom.mk' (fun l : code.L => PC4933.comm m2 (eL.symm l) d)
      (fun l l' => by rw [map_add, comm_add_left])), fun l => (comm_local m2 (eL.symm l) d).subset fun g hg => by
        have h : PC4933.comm m2 (eL.symm (tr g • l)) d ≠ 0 := hg
        rwa [map_smul] at h⟩)
      (fun d d' => Subtype.ext (Dual.ext fun l => comm_add_right _ _ _ _)))
    (fun g d => Subtype.ext (Dual.ext fun l => by
      have h : ((tr g • (⟨toDual (AddMonoidHom.mk' (fun l : code.L => PC4933.comm m2 (eL.symm l) d)
        (fun l l' => by rw [map_add, comm_add_left])), fun l => (comm_local m2 (eL.symm l) d).subset fun g hg => by
        have h : PC4933.comm m2 (eL.symm (tr g • l)) d ≠ 0 := hg
        rwa [map_smul] at h⟩ : LocDual T code.L) : LocDual T code.L) : Dual code.L) l = PC4933.comm m2 (eL.symm (tr g⁻¹ • l)) d := Dual.tr_smul_apply _ _ _
      refine Eq.trans ?_ h.symm
      change PC4933.comm m2 (eL.symm l) (tr g • d) = _
      rw [map_smul, comm_tr_left, inv_inv]))
theorem Th_apply (d c : Lat T F2) : (Th d : Dual code.L) (eL c) = PC4933.comm m2 c d := by
  change PC4933.comm m2 (eL.symm (eL c)) d = _
  rw [LinearEquiv.symm_apply_apply]

theorem Th_injective : Function.Injective Th := by
  rw [injective_iff_map_eq_zero]
  intro d hd
  refine Lat.ext fun g => ?_
  have h1 := Th_apply d (sg g 1)
  rw [hd, comm_sg, m2_apply, one_mul] at h1
  exact (injective_iff_map_eq_zero (frac 2)).mp (frac_injective 2) _ h1.symm

theorem Th_surjective : Function.Surjective Th := by
  intro ξ
  have h2 : ∀ g : T, ∃ a : F2, frac 2 a = (ξ : Dual code.L) (eL (sg g 1)) := fun g => exists_frac 2 _ (by
    rw [two_nsmul, ← map_add, ← map_add]
    have : (sg g 1 + sg g 1 : Lat T F2) = 0 := by
      refine Lat.ext fun h => ?_
      rw [Lat.add_apply, two_eq]; rfl
    rw [this, map_zero, map_zero])
  choose a ha using h2
  have hfin : {g | a g ≠ 0}.Finite := by
    refine (ξ.2 (eL (sg 1 1))).subset fun g hg => ?_
    change (ξ : Dual code.L) (tr g • eL (sg 1 1)) ≠ 0
    rw [← map_smul, tr_sg, mul_one, ← ha]
    exact fun h => hg ((injective_iff_map_eq_zero (frac 2)).mp (frac_injective 2) _ h)
  let d : Lat T F2 := (Finsupp.ofSupportFinite a hfin : T →₀ F2)
  have hd : ∀ g, d g = a g := fun g => rfl
  refine ⟨d, Subtype.ext (Dual.ext fun l => ?_)⟩
  obtain ⟨c, rfl⟩ := eL.surjective l
  rw [Th_apply]
  induction c using lat_induction with
  | h0 => rw [comm_zero_left, map_zero, map_zero]
  | ha f g hf hg => rw [comm_add_left, map_add, map_add, hf, hg]
  | hs g b =>
    rw [comm_sg, m2_apply, hd]
    obtain rfl | rfl : b = 0 ∨ b = 1 := by revert b; decide
    · have : (sg g 0 : Lat T F2) = 0 := Finsupp.single_zero g
      rw [this, map_zero, map_zero, zero_mul, map_zero]
    · rw [one_mul, ha]

theorem creat_eq (v : Lat T V) : code.creat v = Th (syn2 v) := by
  refine Subtype.ext (Dual.ext fun l => ?_)
  obtain ⟨c, rfl⟩ := eL.surjective l
  rw [Th_apply, PauliCode.creat_apply, eL_coe]
  exact comm_M c v

/-- the sector of a syndrome -/
def cl : Lat T F2 →ₗ[MonoidAlgebra ℤ T] code.Sectors := (LinearMap.range code.creat).mkQ ∘ₗ Th
theorem cl_surjective : Function.Surjective cl := (Submodule.mkQ_surjective _).comp Th_surjective
theorem cl_eq_zero (d : Lat T F2) : cl d = 0 ↔ fib kap d = 0 := by
  have h : cl d = 0 ↔ Th d ∈ LinearMap.range code.creat := Submodule.Quotient.mk_eq_zero _
  rw [h]
  constructor
  · rintro ⟨v, hv⟩
    rw [creat_eq] at hv
    rw [← Th_injective hv, fib_syn2]
  · intro h
    obtain ⟨v, rfl⟩ := mem_range_syn2 h
    exact ⟨v, creat_eq v⟩

def qq : code.Sectors →+ (G →₀ F2) :=
  AddMonoidHom.liftOfSurjective cl.toAddMonoidHom cl_surjective ⟨fib kap, fun d hd => (cl_eq_zero d).mp hd⟩
theorem qq_cl (d : Lat T F2) : qq (cl d) = fib kap d :=
  AddMonoidHom.liftOfRightInverse_comp_apply cl.toAddMonoidHom _ (Function.rightInverse_surjInv cl_surjective) ⟨fib kap, fun d hd => (cl_eq_zero d).mp hd⟩ d

/-- the point-like sectors of the code are layers of toric codes -/
def layers : Layers code.Sectors where
  q := qq
  inj := by
    rw [injective_iff_map_eq_zero]
    intro s hs
    obtain ⟨d, rfl⟩ := cl_surjective s
    rw [qq_cl] at hs
    exact (cl_eq_zero d).mpr hs
  q_tr g s c := by
    obtain ⟨d, rfl⟩ := cl_surjective s
    rw [← map_smul, qq_cl, qq_cl]
    exact fib_tr kap kap_mul g d c
  e₀ := cl (sg 1 1)
  q_e₀ := by rw [qq_cl, fib_sg]; rfl

/-- **The hypotheses of statement 2 of `Check.lean` can be satisfied with a nonzero module of sectors.** -/
theorem statement2_not_vacuous : ∃ (c : PauliCode T V) (P : PTheory T c.Sectors), P.PlanonModular ∧ Nontrivial c.Sectors :=
  ⟨code, layers.pTheory, layers.planonModular, ⟨⟨layers.e₀, 0, layers.nontrivial⟩⟩⟩

#print axioms statement2_not_vacuous

/-- the conclusion for this example, obtained from the package -/
example := PauliCode.constraint_group_dual code layers.pTheory layers.planonModular

end Ex
