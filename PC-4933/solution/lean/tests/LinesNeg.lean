import Neg4
import LinesX
/-! Control for Proposition 15, by reviewer R17 (names and comments adapted).  For the p-theory of `Neg` (the X-cube lineon sector, `n = 2`, `C ≇ W₁`) ALL sequences with values in `F₂³` form a group of lines with
`Y_fin = S` (structure `Lines`).  So this structure alone does not give the conclusion of Proposition 15, and by Proposition 15 there is no nondegenerate braiding on `Y^N` for any multiple `N` of `n r`: the nondegenerate form cannot be omitted. -/
open Module PC4933 Ex Neg
noncomputable section
namespace LinesNeg

theorem shp_eq_sh (f : Pol) : shp 1 f = R11.Ex.sh 2 1 f := Finsupp.ext fun k => by
  rw [shp_apply, R11.Ex.sh_apply]; exact congrArg f (by ring)

abbrev su (x : Neg.S) : Pol := x.1 0 + x.1 1 + x.1 2

def seq (x : Neg.S) (k : ℤ) : Fin 3 → F2 := ![x.1 0 k, x.1 1 k, R11.Ex.tail 2 k (su x)]

theorem su_add (x y : Neg.S) : su (x + y) = su x + su y := by
  change (x.1 0 + y.1 0) + (x.1 1 + y.1 1) + (x.1 2 + y.1 2) = _
  unfold su; abel

def emb : Neg.S →+ (ℤ → Fin 3 → F2) := AddMonoidHom.mk' seq (fun x y => by
  funext k c
  fin_cases c
  · rfl
  · rfl
  · change R11.Ex.tail 2 k (su (x + y)) = R11.Ex.tail 2 k (su x) + R11.Ex.tail 2 k (su y)
    rw [su_add, map_add])

theorem emb0 (x : Neg.S) (k : ℤ) : emb x k 0 = x.1 0 k := rfl
theorem emb1 (x : Neg.S) (k : ℤ) : emb x k 1 = x.1 1 k := rfl
theorem emb2 (x : Neg.S) (k : ℤ) : emb x k 2 = R11.Ex.tail 2 k (su x) := rfl

theorem aug_su (x : Neg.S) : R11.Ex.aug 2 (su x) = 0 := by
  have h : eps (x.1 0) + eps (x.1 1) + eps (x.1 2) = 0 := x.2
  change eps (x.1 0 + x.1 1 + x.1 2) = 0
  rw [map_add, map_add, h]

theorem emb_inj : Function.Injective emb := by
  refine (injective_iff_map_eq_zero _).mpr fun x hx => ?_
  have h0 : x.1 0 = 0 := Finsupp.ext fun k => congrFun (congrFun hx k) 0
  have h1 : x.1 1 = 0 := Finsupp.ext fun k => congrFun (congrFun hx k) 1
  have h2 : su x = 0 := LinesX.eq_zero_of_tail 2 fun k => congrFun (congrFun hx k) 2
  have h3 : x.1 2 = 0 := by unfold su at h2; rwa [h0, h1, zero_add, zero_add] at h2
  exact S_ext fun a => by fin_cases a <;> assumption

theorem emb_tr (x : Neg.S) (k : ℤ) : emb (tr w • x) k = emb x (k - 1) := by
  have h : ∀ a, (tr w • x).1 a = R11.Ex.sh 2 1 (x.1 a) := fun a => by rw [trS, cd_w, shp_eq_sh]
  funext c
  fin_cases c
  · change (tr w • x).1 0 k = x.1 0 (k - 1); rw [h, R11.Ex.sh_apply]
  · change (tr w • x).1 1 k = x.1 1 (k - 1); rw [h, R11.Ex.sh_apply]
  · change R11.Ex.tail 2 k ((tr w • x).1 0 + (tr w • x).1 1 + (tr w • x).1 2) = R11.Ex.tail 2 (k - 1) (su x)
    rw [h, h, h, ← map_add, ← map_add, LinesX.tail_sh']

theorem emb_fin (x : Neg.S) : {k | emb x k ≠ 0}.Finite := by
  refine (((x.1 0).hasFiniteSupport.union (x.1 1).hasFiniteSupport).union (LinesX.tail_finite 2 (aug_su x))).subset fun k hk => ?_
  by_contra h
  simp only [Set.mem_union, not_or] at h
  refine hk (funext fun c => ?_)
  fin_cases c
  · exact not_not.mp h.1.1
  · exact not_not.mp h.1.2
  · exact not_not.mp h.2

theorem emb_sur {y : ℤ → Fin 3 → F2} (hy : {k | y k ≠ 0}.Finite) : ∃ x, emb x = y := by
  have h : ∀ j, (Function.support fun k => y k j).Finite := fun j => hy.subset fun k hk h => hk (congrFun h j)
  let c : Fin 3 → Pol := fun j => Finsupp.ofSupportFinite _ (h j)
  have hc : ∀ j k, c j k = y k j := fun _ _ => rfl
  have h3 : c 0 + c 1 + (LinesX.dif 2 (c 2) - c 0 - c 1) = LinesX.dif 2 (c 2) := by abel
  refine ⟨mk3 ![c 0, c 1, LinesX.dif 2 (c 2) - c 0 - c 1] ?_, funext fun k => funext fun j => ?_⟩
  · change eps (c 0) + eps (c 1) + eps (LinesX.dif 2 (c 2) - c 0 - c 1) = 0
    rw [← map_add, ← map_add, h3]; exact LinesX.aug_dif 2 (c 2)
  · fin_cases j
    · exact hc 0 k
    · exact hc 1 k
    · change R11.Ex.tail 2 k (c 0 + c 1 + (LinesX.dif 2 (c 2) - c 0 - c 1)) = y k 2
      rw [h3, LinesX.tail_dif, hc]

/-- `Y_S`: all sequences in `F₂³` -/
def YS : Lines Neg.S w (Fin 3 → F2) where
  lines := ⊤
  shift_mem _ _ _ := AddSubgroup.mem_top _
  ℓ := 1
  mem_of_pieces _ _ := AddSubgroup.mem_top _
  emb := emb
  emb_injective := emb_inj
  emb_tr := emb_tr
  mem_range y := ⟨by rintro ⟨x, rfl⟩; exact ⟨AddSubgroup.mem_top _, emb_fin x⟩, fun h => emb_sur h.2⟩

theorem w_transverse (o : Neg.P.Orientation) : Neg.P.η (Additive.ofMul w) ∉ o.1 := by
  obtain ⟨p₀, hp₀, ho⟩ := o.2
  obtain ⟨a, ha⟩ := (planon_iff p₀).mp hp₀
  rw [← ho]
  intro h
  have h1 : Submodule.span ℝ {v | ∃ g ∈ (stab p₀ : Subgroup T), v = fusion.η (Additive.ofMul g)} ≤ LinearMap.ker (LinearMap.proj a : (Fin 3 → ℝ) →ₗ[ℝ] ℝ) := by
    refine Submodule.span_le.mpr ?_
    rintro _ ⟨g, hg, rfl⟩
    have h2 : cd a g = 0 := (only_stab ha g).mp hg
    change ((cd a g : ℤ) : ℝ) = 0
    rw [h2, Int.cast_zero]
  have h3 := h1 h
  change ((cd a w : ℤ) : ℝ) = 0 at h3
  rw [cd_w, Int.cast_one] at h3
  exact one_ne_zero h3

/-- The assumptions of Proposition 15 on the lines hold (with `YS`), but the conclusion is false; so there is no nondegenerate form for any multiple `N` of `n r`. -/
theorem no_braiding : ¬ Nonempty (Neg.P.C ≃+ Neg.P.W₁) ∧ ∃ r : ℕ, 0 < r ∧ ∀ (N : ℕ) (hN : 0 < N), Neg.P.n * r ∣ N → IsEmpty (YS.Braiding Neg.P hN) := by
  obtain ⟨r, hr, h⟩ := PTheory.constraint_group_dual_of_lines planonModular w_transverse YS
  exact ⟨not_iso, r, hr, fun N hN hd => ⟨fun β => not_iso (h N hN hd ⟨β⟩).2.2.2.2⟩⟩

end LinesNeg
#print axioms LinesNeg.no_braiding
