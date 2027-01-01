import XcubeFinal
import PC4933.Css

/-!
# The X-cube model, part 6: Corollary A2 for the X-cube code

The X-cube code is a CSS code: its cube terms are of `X` type and its vertex terms of `Z` type.  `S_X` consists of the sectors of fractons (only cube terms are violated), `S_Z` of those
of lineons.  The file shows `W₁^X ≅ ℤ_n` and `W₁^Z ≅ ℤ_n²` and obtains `C_X ≅ ℤ_n²` and `C_Z ≅ ℤ_n` from `PauliCode.css_constraint_group_dual`.  In particular `C_X` is not isomorphic to
`W₁^X` for `n > 1`: the isomorphism of `C` with `W₁` pairs the two kinds of sectors.
-/

open Module PC4933

noncomputable section

set_option linter.unusedSectionVars false

namespace XC

open R11.Ex (T3 X L sh aug SV VX ιX JX fus emb bas emb_bas pl augM aV)

variable (n : ℕ) [NeZero n]

/-! ### the CSS structure -/

/-- the Pauli operators of the unit cell without `Z` part -/
def PX : AddSubgroup (Cell n) where
  carrier := {a | ∀ μ, a (μ, 1) = 0}
  zero_mem' := fun _ => rfl
  add_mem' := fun {a b} ha hb μ => by rw [Pi.add_apply, ha μ, hb μ, add_zero]
  neg_mem' := fun {a} ha μ => by rw [Pi.neg_apply, ha μ, neg_zero]

/-- the Pauli operators of the unit cell without `X` part -/
def PZ : AddSubgroup (Cell n) where
  carrier := {a | ∀ μ, a (μ, 0) = 0}
  zero_mem' := fun _ => rfl
  add_mem' := fun {a b} ha hb μ => by rw [Pi.add_apply, ha μ, hb μ, add_zero]
  neg_mem' := fun {a} ha μ => by rw [Pi.neg_apply, ha μ, neg_zero]

/-- the `X` part of a Pauli operator of the unit cell -/
def xpart : Cell n →+ Cell n := AddMonoidHom.mk' (fun a j => if j.2 = 0 then a j else 0) (fun a b => funext fun j => by
  rw [Pi.add_apply, Pi.add_apply]; split_ifs
  · rfl
  · rw [add_zero])

theorem xpart_mem (a : Cell n) : xpart n a ∈ PX n := fun μ => by
  change (if ((μ, 1) : JX).2 = 0 then a (μ, 1) else 0) = 0
  rw [ite_eq_right (by simp)]

theorem sub_xpart_mem (a : Cell n) : a - xpart n a ∈ PZ n := fun μ => by
  change a (μ, 0) - (if ((μ, 0) : JX).2 = 0 then a (μ, 0) else 0) = 0
  rw [ite_eq_left rfl, sub_self]

/-- the `X` part of an operator -/
def EX : Lat T3 (Cell n) →ₗ[MonoidAlgebra ℤ T3] Lat T3 (Cell n) := PauliCode.vmap (xpart n)

theorem EX_apply (p : Lat T3 (Cell n)) (g : T3) : EX n p g = xpart n (p g) := rfl

theorem cmp_EX_X (p : Lat T3 (Cell n)) (μ : Fin 3) : cmp n (μ, 0) (EX n p) = cmp n (μ, 0) p := Lat.ext fun g => by
  change (if ((μ, 0) : JX).2 = 0 then p g (μ, 0) else 0) = p g (μ, 0)
  rw [ite_eq_left rfl]

theorem cmp_EX_Z (p : Lat T3 (Cell n)) (μ : Fin 3) : cmp n (μ, 1) (EX n p) = 0 := Lat.ext fun g => xpart_mem n (p g) μ

theorem EX_cube : EX n (cube n) = cube n := op_ext n fun μ => ⟨cmp_EX_X n _ μ, by rw [cmp_EX_Z, cmp_cube_Z]⟩

theorem cmp_vertex_X (k μ : Fin 3) : cmp n (μ, 0) (vertex n k) = 0 := by unfold vertex; rw [map_sub, cmp_leg_X, cmp_leg_X, sub_self]

theorem EX_vertex (k : Fin 3) : EX n (vertex n k) = 0 := op_ext n fun μ => ⟨by rw [cmp_EX_X, cmp_vertex_X, map_zero], by rw [cmp_EX_Z, map_zero]⟩

/-- the `X` part of a stabilizer is a stabilizer -/
theorem EX_mem {l : Lat T3 (Cell n)} (hl : l ∈ stabilizers n) : EX n l ∈ stabilizers n := by
  have h : stabilizers n ≤ (stabilizers n).comap (EX n) := by
    refine Submodule.span_le.mpr ?_
    have hv : ∀ k, vertex n k ∈ (stabilizers n).comap (EX n) := fun k => by
      rw [Submodule.mem_comap, EX_vertex]; exact Submodule.zero_mem _
    rintro q (rfl | rfl | rfl | rfl)
    · change EX n (cube n) ∈ stabilizers n
      rw [EX_cube]; exact Submodule.subset_span (by simp)
    · exact hv 0
    · exact hv 1
    · exact hv 2
  exact h hl

/-- the X-cube code is a CSS code -/
def css : (code n).CSS where
  PX := PX n
  PZ := PZ n
  compl := by
    constructor
    · rw [AddSubgroup.disjoint_def]
      intro a h1 h2
      funext ⟨μ, s⟩
      fin_cases s
      · exact h2 μ
      · exact h1 μ
    · rw [codisjoint_iff, eq_top_iff]
      intro a _
      exact AddSubgroup.mem_sup.mpr ⟨_, xpart_mem n a, _, sub_xpart_mem n a, add_sub_cancel _ _⟩
  commX := fun a ha b hb => by
    change ω₀ n a b = 0
    rw [ω₀_apply, Finset.sum_eq_zero, map_zero]
    intro μ _; rw [hb μ, ha μ, mul_zero, zero_mul, sub_zero]
  commZ := fun a ha b hb => by
    change ω₀ n a b = 0
    rw [ω₀_apply, Finset.sum_eq_zero, map_zero]
    intro μ _; rw [hb μ, ha μ, mul_zero, zero_mul, sub_zero]
  split := fun l hl => ⟨EX n l, EX_mem n hl, l - EX n l, Submodule.sub_mem _ hl (EX_mem n hl), fun g => xpart_mem n (l g),
    fun g => sub_xpart_mem n (l g), (add_sub_cancel _ _).symm⟩

/-! ### the syndromes of the two parts of an excitation -/

theorem gf_D (ζ : LocDual T3 (St n)) (m : St n) : gf ((css n).D ζ) m = gf ζ ((css n).EL m) := Lat.ext fun g => by
  rw [gf_apply, gf_apply, PauliCode.CSS.D_apply, map_smul]

theorem EL_cubeL : (css n).EL (cubeL n) = cubeL n := Subtype.ext (Lat.ext fun g => (css n).e_of_mem_X (fun μ => DFunLike.congr_fun (cmp_cube_Z n μ) g))

theorem EL_vertexL (k : Fin 3) : (css n).EL (vertexL n k) = 0 := Subtype.ext (Lat.ext fun g => (css n).e_of_mem_Z (fun μ => DFunLike.congr_fun (cmp_vertex_X n k μ) g))

theorem gf_zero' (ζ : LocDual T3 (St n)) : gf ζ 0 = 0 := Lat.ext fun g => by rw [gf_apply, smul_zero, map_zero]; rfl

theorem syE_D (ζ : LocDual T3 (St n)) : syE n ((css n).D ζ) = syE n ζ := lf_injective n (by rw [lf_syE, lf_syE, gf_D, EL_cubeL])
theorem syM_D (k : Fin 3) (ζ : LocDual T3 (St n)) : syM n k ((css n).D ζ) = 0 := lf_injective n (by rw [lf_syM, gf_D, EL_vertexL, gf_zero', map_zero])

/-- the class of the `X` part: the fractons -/
theorem Ψ_D (ζ : LocDual T3 (St n)) (k : Fin 3) : (Ψ₀ n ((css n).D ζ)).1 (k, 0) = (Ψ₀ n ζ).1 (k, 0) ∧ (Ψ₀ n ((css n).D ζ)).1 (k, 1) = 0 := by
  unfold Ψ₀
  rw [Θ_zero, Θ_zero, Θ_one, syE_D, syM_D, map_zero]
  exact ⟨rfl, rfl⟩

/-- the class of the `Z` part: the lineons -/
theorem Ψ_sub_D (ζ : LocDual T3 (St n)) (k : Fin 3) : (Ψ₀ n (ζ - (css n).D ζ)).1 (k, 0) = 0 ∧ (Ψ₀ n (ζ - (css n).D ζ)).1 (k, 1) = (Ψ₀ n ζ).1 (k, 1) := by
  have h : ∀ j, (Ψ₀ n (ζ - (css n).D ζ)).1 j = (Ψ₀ n ζ).1 j - (Ψ₀ n ((css n).D ζ)).1 j := fun j => by rw [map_sub]; rfl
  rw [h, h, (Ψ_D n ζ k).1, (Ψ_D n ζ k).2, sub_self, sub_zero]
  exact ⟨rfl, rfl⟩

/-- the coefficient sums of a sector -/
def sums : (code n).Sectors →+ VX n := (aV n ιX (VX n)).comp (Ψ n).toLinearMap.toAddMonoidHom

theorem sums_apply (x : (code n).Sectors) (j : JX) : (sums n x).1 j = aug n ((Ψ n x).1 j) := rfl

theorem sums_surjective : Function.Surjective (sums n) := (R11.Ex.aV_surjective n ιX (VX n)).comp (Ψ n).surjective

theorem sums_SX {x : (code n).Sectors} (hx : x ∈ (css n).SX) (k : Fin 3) : (sums n x).1 (k, 1) = 0 := by
  obtain ⟨ζ, hζ, rfl⟩ := hx
  have h := (Ψ_D n ζ k).2
  rw [(css n).D_of_mem hζ] at h
  exact (congrArg (aug n) h).trans (map_zero _)

theorem sums_SZ {x : (code n).Sectors} (hx : x ∈ (css n).SZ) (k : Fin 3) : (sums n x).1 (k, 0) = 0 := by
  obtain ⟨ζ, hζ, rfl⟩ := hx
  have h := (Ψ_D n ζ k).1
  rw [(css n).D_eq_zero hζ] at h
  refine (congrArg (aug n) (h.symm.trans ?_)).trans (map_zero _)
  rw [map_zero]; rfl

/-- every sector of fractons has a representative in `S_X` with the same fracton charges, every sector of lineons one in `S_Z` with the same lineon charges -/
theorem exists_parts (x : (code n).Sectors) : (∃ y ∈ (css n).SX, ∀ k, (sums n y).1 (k, 0) = (sums n x).1 (k, 0)) ∧ ∃ y ∈ (css n).SZ, ∀ k, (sums n y).1 (k, 1) = (sums n x).1 (k, 1) := by
  obtain ⟨ζ, rfl⟩ := Submodule.mkQ_surjective _ x
  exact ⟨⟨_, ⟨(css n).D ζ, (css n).D_mem ζ, rfl⟩, fun k => congrArg (aug n) (Ψ_D n ζ k).1⟩, ⟨_, ⟨ζ - (css n).D ζ, (css n).sub_D_mem ζ, rfl⟩, fun k => congrArg (aug n) (Ψ_sub_D n ζ k).2⟩⟩

/-! ### the groups -/

/-- the sectors of `Σ_a S_a` are those with vanishing coefficient sums -/
theorem mem_iSup_planon (x : (code n).Sectors) : x ∈ ⨆ a, (F n).planonModule a ↔ sums n x = 0 := by
  have hspan : ∀ {S : Type} [AddCommGroup S] [Module (MonoidAlgebra ℤ T3) S] (F : FusionTheory T3 S), ⨆ a, F.planonModule a = Submodule.span (MonoidAlgebra ℤ T3) {p | F.IsPlanon p} := by
    intro S _ _ F
    apply le_antisymm
    · exact iSup_le fun a => Submodule.span_mono fun p hp => hp.1
    · exact Submodule.span_le.mpr fun p hp => Submodule.mem_iSup_of_mem (⟨_, p, hp, rfl⟩ : F.Orientation) (Submodule.subset_span ⟨hp, rfl⟩)
  have hmap : ⨆ a, (F n).planonModule a = (⨆ a, (fus n ιX (VX n)).planonModule a).comap (Ψ n).toLinearMap := by
    rw [hspan, hspan]
    apply le_antisymm
    · exact Submodule.span_le.mpr fun p hp => Submodule.subset_span ((isPlanon_iff n p).mp hp)
    · intro x hx
      have h1 : Submodule.span (MonoidAlgebra ℤ T3) {p | (fus n ιX (VX n)).IsPlanon p} ≤ (Submodule.span (MonoidAlgebra ℤ T3) {p | (F n).IsPlanon p}).comap (Ψ n).symm.toLinearMap :=
        Submodule.span_le.mpr fun y hy => Submodule.subset_span ((isPlanon_iff n _).mpr (by rw [LinearEquiv.coe_toLinearMap, (Ψ n).apply_symm_apply]; exact hy))
      have h2 := h1 hx
      rw [Submodule.mem_comap, LinearEquiv.coe_toLinearMap, LinearEquiv.coe_toLinearMap, (Ψ n).symm_apply_apply] at h2
      exact h2
  rw [hmap, Submodule.mem_comap, R11.Ex.iSup_planon n ιX (VX n) (R11.Ex.VX_ax n), R11.Ex.mem_Z]
  exact (Subtype.ext_iff (a1 := sums n x) (a2 := 0)).symm

/-- `W₁(M)` for a direct summand `M` of `S`: the image of `M` under `f`, if `f` vanishes on `M` exactly where all coefficient sums vanish -/
theorem W₁Part_equiv {P : PTheory T3 (code n).Sectors} (hP : P.PlanonModular) (hPF : P.toFusionTheory = F n) {M N : Submodule (MonoidAlgebra ℤ T3) (code n).Sectors}
    (h : IsCompl M N) {G : Type} [AddCommGroup G] (f : M →+ G) (hf : Function.Surjective f) (hker : ∀ x : M, f x = 0 ↔ sums n (x : (code n).Sectors) = 0) :
    Nonempty (P.W₁Part M ≃+ G) := by
  have hW : ∀ x : (code n).Sectors, x ∈ ⨆ a, P.planonModule a ↔ sums n x = 0 := by
    intro x; rw [← mem_iSup_planon, ← hPF]
  have hsplit : Splits P.planonModule M N := by
    have := P.finite_orientation hP
    classical
    have : Fintype P.Orientation := Fintype.ofFinite _
    exact (P.coreData hP).splits_Sa
  have hle : (⨆ a, part P.planonModule M a) ≤ (⨆ a, P.planonModule a).comap M.subtype := iSup_le fun a => Submodule.comap_mono (le_iSup P.planonModule a)
  refine ⟨(QuotientAddGroup.quotientAddEquivOfEq (show (⨆ a, part P.planonModule M a).toAddSubgroup = f.ker from ?_)).trans (QuotientAddGroup.quotientKerEquivOfSurjective f hf)⟩
  ext x
  rw [AddMonoidHom.mem_ker, hker, ← hW]
  constructor
  · intro hx; exact hle hx
  · intro hx
    have h1 := hsplit.projectionOnto_mem h hx
    rw [Submodule.projectionOnto_apply_left] at h1
    exact h1

/-- the charge of a sector of fractons -/
def fX : (css n).SX →+ ZMod n := AddMonoidHom.mk' (fun x => (sums n (x : (code n).Sectors)).1 (0, 0)) (fun x y => by
  rw [Submodule.coe_add, map_add]; rfl)

/-- the two charges of a sector of lineons -/
def fZ : (css n).SZ →+ ZMod n × ZMod n := AddMonoidHom.mk' (fun x => ((sums n (x : (code n).Sectors)).1 (0, 1), (sums n (x : (code n).Sectors)).1 (1, 1))) (fun x y => by
  rw [Submodule.coe_add, map_add]; rfl)

theorem fX_surjective : Function.Surjective (fX n) := by
  intro u
  obtain ⟨x, hx⟩ := sums_surjective n ((R11.Ex.VX_equiv n).symm (u, 0, 0))
  obtain ⟨⟨y, hy, h⟩, -⟩ := exists_parts n x
  refine ⟨⟨y, hy⟩, (h 0).trans ?_⟩
  rw [hx]
  exact congrArg Prod.fst ((R11.Ex.VX_equiv n).apply_symm_apply (u, 0, 0))

theorem fZ_surjective : Function.Surjective (fZ n) := by
  rintro ⟨u, v⟩
  obtain ⟨x, hx⟩ := sums_surjective n ((R11.Ex.VX_equiv n).symm (0, u, v))
  obtain ⟨-, ⟨y, hy, h⟩⟩ := exists_parts n x
  have h1 := (R11.Ex.VX_equiv n).apply_symm_apply (0, u, v)
  refine ⟨⟨y, hy⟩, Prod.ext ((h 0).trans ?_) ((h 1).trans ?_)⟩
  · rw [hx]; exact congrArg (fun p => p.2.1) h1
  · rw [hx]; exact congrArg (fun p => p.2.2) h1

theorem fX_eq_zero (x : (css n).SX) : fX n x = 0 ↔ sums n (x : (code n).Sectors) = 0 := by
  constructor
  · intro h
    obtain ⟨h1, h2, -⟩ := (sums n (x : (code n).Sectors)).2
    have h0 : (sums n (x : (code n).Sectors)).1 (0, 0) = 0 := h
    refine Subtype.ext (funext fun ⟨μ, s⟩ => ?_)
    fin_cases s
    · fin_cases μ
      · exact h0
      · exact h1.symm.trans h0
      · exact (h1.trans h2).symm.trans h0
    · exact sums_SX n x.2 μ
  · intro h
    change (sums n (x : (code n).Sectors)).1 (0, 0) = 0
    rw [h]; rfl

theorem fZ_eq_zero (x : (css n).SZ) : fZ n x = 0 ↔ sums n (x : (code n).Sectors) = 0 := by
  constructor
  · intro h
    obtain ⟨-, -, h3⟩ := (sums n (x : (code n).Sectors)).2
    have h0 : (sums n (x : (code n).Sectors)).1 (0, 1) = 0 := congrArg Prod.fst h
    have h1 : (sums n (x : (code n).Sectors)).1 (1, 1) = 0 := congrArg Prod.snd h
    refine Subtype.ext (funext fun ⟨μ, s⟩ => ?_)
    fin_cases s
    · exact sums_SZ n x.2 μ
    · fin_cases μ
      · exact h0
      · exact h1
      · rw [h0, h1, zero_add, zero_add] at h3; exact h3
  · intro h
    change ((sums n (x : (code n).Sectors)).1 (0, 1), (sums n (x : (code n).Sectors)).1 (1, 1)) = 0
    rw [h]; rfl

/-- **Corollary A2 for the X-cube code.**  `W₁^X ≅ ℤ_n`, `W₁^Z ≅ ℤ_n²`, `C_X ≅ ℤ_n²`, `C_Z ≅ ℤ_n`. -/
theorem xcube_css : ∃ e : ∀ a : (F n).Orientation, (F n).Ta a ≃* Multiplicative (Fin 2 → ℤ),
    ((code n).theory bas emb emb_bas (hmob n) e).PlanonModular ∧
    Nonempty (((code n).theory bas emb emb_bas (hmob n) e).W₁Part (css n).SX ≃+ ZMod n) ∧
    Nonempty (((code n).theory bas emb emb_bas (hmob n) e).W₁Part (css n).SZ ≃+ ZMod n × ZMod n) ∧
    Nonempty (((code n).theory bas emb emb_bas (hmob n) e).CPart (css n).SX ≃+ ZMod n × ZMod n) ∧
    Nonempty (((code n).theory bas emb emb_bas (hmob n) e).CPart (css n).SZ ≃+ ZMod n) := by
  obtain ⟨e, hP, -, -⟩ := xcube_code_satisfies_all n
  have hcell : Finite (Cell n) := inferInstance
  obtain ⟨wX⟩ := W₁Part_equiv n hP rfl (css n).isCompl (fX n) (fX_surjective n) (fX_eq_zero n)
  obtain ⟨wZ⟩ := W₁Part_equiv n hP rfl (css n).isCompl.symm (fZ n) (fZ_surjective n) (fZ_eq_zero n)
  obtain ⟨⟨cX⟩, ⟨cZ⟩⟩ := (code n).css_constraint_group_dual (css n) _ hP
  obtain ⟨d₁⟩ := dual_equiv (ZMod n)
  obtain ⟨d₂⟩ := dual_equiv (ZMod n × ZMod n)
  exact ⟨e, hP, ⟨wX⟩, ⟨wZ⟩, ⟨(cX.trans (AddEquiv.addMonoidHomCongrLeft wZ)).trans d₂⟩, ⟨(cZ.trans (AddEquiv.addMonoidHomCongrLeft wX)).trans d₁⟩⟩

/-- the isomorphism does not hold for `S_X` alone: `C_X` is not isomorphic to `W₁^X` for `n > 1` -/
theorem xcube_not_sectorwise (hn : 1 < n) : ∃ e : ∀ a : (F n).Orientation, (F n).Ta a ≃* Multiplicative (Fin 2 → ℤ),
    ((code n).theory bas emb emb_bas (hmob n) e).PlanonModular ∧
    IsEmpty (((code n).theory bas emb emb_bas (hmob n) e).CPart (css n).SX ≃+ ((code n).theory bas emb emb_bas (hmob n) e).W₁Part (css n).SX) := by
  obtain ⟨e, hP, ⟨wX⟩, -, ⟨cX⟩, -⟩ := xcube_css n
  refine ⟨e, hP, ⟨fun f => ?_⟩⟩
  have h := Nat.card_congr ((cX.symm.trans f).trans wX).toEquiv
  rw [Nat.card_prod, Nat.card_zmod] at h
  nlinarith

end XC

#print axioms XC.xcube_css
#print axioms XC.xcube_not_sectorwise
