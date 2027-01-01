import Neg2
/-! The formal `C` and `W₁` of the p-theory of Section 9 (n = 2) have exactly 2 and 4 elements, as claimed in `solution.md` (`C ≅ ℤ_n`, `W₁ ≅ ℤ_n²`) -/
open PC4933 Module
noncomputable section
namespace Neg
open Ex

theorem comp_zero {a : Fin 3} {x : S} (h : x ∈ P.K (oo a)) : x.1 a = 0 := by
  refine shp_fix (c := 1) one_ne_zero (Finsupp.ext fun k => ?_)
  have h1 : bb (pl a (-1 + k)) x = 0 := h ⟨pl a (-1 + k), pl_mem a _⟩
  rw [bb_pl, show -1 + k + 1 = k by ring] at h1
  rw [shp_apply]; exact CharTwo.add_eq_zero.mp h1

/-- the value at `t = 1` of a plane charge -/
def ec (a : Fin 3) : (S ⧸ P.K (oo a)) →+ F2 :=
  QuotientAddGroup.lift (P.K (oo a)).toAddSubgroup (AddMonoidHom.mk' (fun x : S => eps (x.1 a)) (fun x y => map_add eps (x.1 a) (y.1 a)))
    (fun x hx => by
      change eps (x.1 a) = 0
      rw [comp_zero hx, map_zero])
theorem ec_mk (a : Fin 3) (x : S) : ec a ((P.K (oo a)).mkQ x) = eps (x.1 a) := rfl

theorem oo_inj {a b : Fin 3} (h : oo a = oo b) : a = b := comp_eq (pl_only a 0) (pl_only b 0) (congrArg Subtype.val h)

theorem C_nontrivial : Nontrivial P.C := by
  choose idx hidx using oo_surj
  let q₀ : P.Q := fun o => (P.K o).mkQ (zz (idx o))
  refine ⟨⟨(LinearMap.range P.π).mkQ q₀, 0, fun h => ?_⟩⟩
  rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h
  obtain ⟨x, hx⟩ := h
  have h1 : ∀ a, eps (x.1 a) = eps ((zz a).1 a) := fun a => by
    have h2 := congrArg (ec a) (congrFun hx (oo a))
    have h3 : idx (oo a) = a := oo_inj (hidx (oo a))
    change ec a ((P.K (oo a)).mkQ x) = ec a ((P.K (oo a)).mkQ (zz (idx (oo a)))) at h2
    rw [h3, ec_mk, ec_mk] at h2
    exact h2
  have h4 : eps (x.1 0) + eps (x.1 1) + eps (x.1 2) = 0 := x.2
  rw [h1, h1, h1, zz_comp, zz_comp, zz_comp, Pi.single_eq_same, Pi.single_eq_of_ne (by decide), Pi.single_eq_of_ne (by decide), eps_single, map_zero, add_zero, add_zero] at h4
  exact one_ne_zero h4

/-- **`C` has two elements** -/
theorem card_C : Nat.card P.C = 2 := by
  obtain ⟨s, hs⟩ := exists_surj
  have : Finite P.C := Finite.of_surjective s hs
  have := C_nontrivial
  have h1 : Nat.card P.C ≤ Nat.card F2 := Nat.card_le_card_of_surjective s hs
  have h2 : 1 < Nat.card P.C := Finite.one_lt_card
  rw [Nat.card_zmod] at h1
  omega

/-- the part of a sector in the component `a`, if its value at `t = 1` is zero -/
def part (d : S) (hd : d ∈ NN) (a : Fin 3) : S := mk3 (Pi.single a (d.1 a)) (by
  have h1 : ∀ b, eps ((Pi.single a (d.1 a) : Fin 3 → Pol) b) = 0 := fun b => by
    by_cases hb : b = a
    · subst hb; rw [Pi.single_eq_same]; exact hd b
    · rw [Pi.single_eq_of_ne hb, map_zero]
  rw [h1, h1, h1]; rfl)

theorem part_mem (d : S) (hd : d ∈ NN) (a : Fin 3) : part d hd a ∈ fusion.planonModule (oo a) := by
  have hs : (part d hd a).1 a = d.1 a := Pi.single_eq_same (M := fun _ => Pol) a _
  have hn : ∀ b, b ≠ a → (part d hd a).1 b = 0 := fun b hb => Pi.single_eq_of_ne (M := fun _ => Pol) hb _
  by_cases h : d.1 a = 0
  · have : part d hd a = 0 := S_ext fun b => by
      by_cases hb : b = a
      · subst hb; rw [hs, h]; rfl
      · rw [hn b hb]; rfl
    rw [this]; exact Submodule.zero_mem _
  · have ho : Only (part d hd a) a := ⟨by rw [hs]; exact h, hn⟩
    exact Submodule.subset_span ⟨(planon_iff _).mpr ⟨a, ho⟩, orientation_eq ho (pl_only a 0)⟩

/-- **`W₁` has four elements** -/
theorem card_W : Nat.card P.W₁ = 4 := by
  obtain ⟨i, hi⟩ := exists_inj
  -- every sector is equivalent to some `ww v`
  have hs : Function.Surjective (fun v : F2 × F2 => (⨆ o, fusion.planonModule o).mkQ (ww v)) := by
    intro w
    obtain ⟨x, rfl⟩ := Submodule.mkQ_surjective _ w
    refine ⟨(eps (x.1 0), eps (x.1 1)), ?_⟩
    change (⨆ o, fusion.planonModule o).mkQ (ww (eps (x.1 0), eps (x.1 1))) = (⨆ o, fusion.planonModule o).mkQ x
    rw [eq_comm, ← sub_eq_zero, ← map_sub, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
    have hx : eps (x.1 0) + eps (x.1 1) + eps (x.1 2) = 0 := x.2
    have hd : x - ww (eps (x.1 0), eps (x.1 1)) ∈ NN := by
      intro a
      have h1 : ∀ (f : Pol) (u : F2), eps (f - Finsupp.single 0 u) = eps f - u := fun f u => by rw [map_sub, eps_single]
      fin_cases a
      · exact (h1 _ _).trans (sub_self _)
      · exact (h1 _ _).trans (sub_self _)
      · refine (h1 _ _).trans ?_
        change eps (x.1 2) - (eps (x.1 0) + eps (x.1 1)) = 0
        have h2 : ∀ a b c : F2, a + b + c = 0 → c - (a + b) = 0 := by decide
        exact h2 _ _ _ hx
    generalize x - ww (eps (x.1 0), eps (x.1 1)) = d at hd
    have h3 : d = ∑ a, part d hd a := by
      rw [Fin.sum_univ_three]
      refine S_ext fun b => ?_
      change d.1 b = ((Pi.single 0 (d.1 0) : Fin 3 → Pol) b + (Pi.single 1 (d.1 1) : Fin 3 → Pol) b) + (Pi.single 2 (d.1 2) : Fin 3 → Pol) b
      fin_cases b
      · change d.1 0 = ((Pi.single 0 (d.1 0) : Fin 3 → Pol) 0 + (Pi.single 1 (d.1 1) : Fin 3 → Pol) 0) + (Pi.single 2 (d.1 2) : Fin 3 → Pol) 0
        rw [Pi.single_eq_same, Pi.single_eq_of_ne (by decide), Pi.single_eq_of_ne (by decide), add_zero, add_zero]
      · change d.1 1 = ((Pi.single 0 (d.1 0) : Fin 3 → Pol) 1 + (Pi.single 1 (d.1 1) : Fin 3 → Pol) 1) + (Pi.single 2 (d.1 2) : Fin 3 → Pol) 1
        rw [Pi.single_eq_same, Pi.single_eq_of_ne (by decide), Pi.single_eq_of_ne (by decide), zero_add, add_zero]
      · change d.1 2 = ((Pi.single 0 (d.1 0) : Fin 3 → Pol) 2 + (Pi.single 1 (d.1 1) : Fin 3 → Pol) 2) + (Pi.single 2 (d.1 2) : Fin 3 → Pol) 2
        rw [Pi.single_eq_same, Pi.single_eq_of_ne (by decide), Pi.single_eq_of_ne (by decide), add_zero, zero_add]
    rw [h3]
    exact Submodule.sum_mem _ fun a _ => (le_iSup fusion.planonModule (oo a)) (part_mem d hd a)
  have hfin : Finite P.W₁ := Finite.of_surjective _ hs
  have h1 : Nat.card P.W₁ ≤ Nat.card (F2 × F2) := Nat.card_le_card_of_surjective _ hs
  have h2 : Nat.card (F2 × F2) ≤ Nat.card P.W₁ := Nat.card_le_card_of_injective i hi
  rw [Nat.card_prod, Nat.card_zmod] at h1 h2
  omega

#print axioms card_C
#print axioms card_W

end Neg
