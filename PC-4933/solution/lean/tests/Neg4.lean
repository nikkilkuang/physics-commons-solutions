import Neg3
import PC4933.Compact
/-! The p-theory of Section 9 (`n = 2`, `|C| = 2`, `|W₁| = 4`) has a compactification of length `m = 1`, with 16 anyons, in which every anyon is equal to its translate.  So the definition
`PTheory.AbelianCompactification` is not contradictory, and in Proposition 13(2) the hypothesis `n ∣ m` cannot be dropped.  (Example (i) after Proposition 13 of `solution.md`, for `n = 2`, `m = 1`.) -/
open PC4933 Module
noncomputable section
namespace Neg
open Ex

/-- the derivative at `t = 1`: `∑_k k f_k` -/
def der : Pol →+ F2 := Finsupp.liftAddHom fun k => AddMonoidHom.mulLeft (k : F2)
theorem der_single (k : ℤ) (u : F2) : der (Finsupp.single k u) = k * u := by unfold der; rw [Finsupp.liftAddHom_apply_single]; rfl
theorem der_shp (f : Pol) : der (shp 1 f) = der f + eps f := by
  induction f using Finsupp.induction_linear with
  | zero => rw [map_zero, map_zero, map_zero, add_zero]
  | add f g hf hg => rw [map_add, map_add, map_add, map_add, hf, hg]; abel
  | single k u => rw [shp_single, der_single, der_single, eps_single]; push_cast; ring

theorem exists_div (f : Pol) : ∃ g, f = shp 1 g - g + Finsupp.single 0 (eps f) := by
  induction f using Finsupp.induction_linear with
  | zero => exact ⟨0, by rw [map_zero, map_zero, sub_zero, Finsupp.single_zero, add_zero]⟩
  | add f f' h h' =>
    obtain ⟨g, hg⟩ := h
    obtain ⟨g', hg'⟩ := h'
    refine ⟨g + g', ?_⟩
    conv_lhs => rw [hg, hg']
    rw [map_add, map_add, Finsupp.single_add]; abel
  | single k u =>
    rw [eps_single]
    induction k using Int.induction_on with
    | zero => exact ⟨0, by rw [map_zero, sub_zero, zero_add]⟩
    | succ i hi =>
      obtain ⟨g, hg⟩ := hi
      refine ⟨g + Finsupp.single (i : ℤ) u, ?_⟩
      rw [map_add, shp_single, add_comm 1 (i : ℤ)]
      conv_rhs => rw [add_sub_add_comm, add_right_comm, ← hg]
      abel
    | pred i hi =>
      obtain ⟨g, hg⟩ := hi
      refine ⟨g - Finsupp.single (-(i : ℤ) - 1) u, ?_⟩
      rw [map_sub, shp_single, show 1 + (-(i : ℤ) - 1) = -(i : ℤ) by ring]
      have h1 : shp 1 g - Finsupp.single (-(i : ℤ)) u - (g - Finsupp.single (-(i : ℤ) - 1) u) + Finsupp.single 0 u
          = (shp 1 g - g + Finsupp.single 0 u) - Finsupp.single (-(i : ℤ)) u + Finsupp.single (-(i : ℤ) - 1) u := by abel
      rw [h1, ← hg]; abel

/-- the translation `(1,1,1)` -/
def w : T := Multiplicative.ofAdd fun _ => 1
theorem cd_w (a : Fin 3) : cd a w = 1 := rfl

/-- the anyons: `ℤ₂⁴` -/
abbrev An := (F2 × F2) × (F2 × F2)
def form (u v : An) : F2 := u.1.1 * v.1.1 + u.1.2 * v.1.2 + (u.1.1 + u.1.2) * (v.1.1 + v.1.2) + u.2.1 * v.2.2 + u.2.2 * v.2.1
theorem form_symm : ∀ u v : An, form u v = form v u := by decide
theorem form_nondeg : ∀ u : An, (∀ v, form u v = 0) → u = 0 := by decide

/-- the component `a` -/
def comp (a : Fin 3) : S →+ Pol := AddMonoidHom.mk' (fun x => x.1 a) (fun _ _ => rfl)
def mu : S →+ F2 := der.comp (comp 0) + der.comp (comp 1) + der.comp (comp 2)
theorem mu_apply (x : S) : mu x = der (x.1 0) + der (x.1 1) + der (x.1 2) := rfl
/-- the anyon of a sector: `(f₁(1), f₂(1), ∑ f_a'(1), 0)` -/
def io : S →+ An := ((eps.comp (comp 0)).prod (eps.comp (comp 1))).prod (mu.prod 0)
theorem io_apply (x : S) : io x = ((eps (x.1 0), eps (x.1 1)), (mu x, 0)) := rfl

theorem io_tr (x : S) : io (tr w • x) = io x := by
  rw [io_apply, io_apply, trS, trS, eps_shp, eps_shp]
  have h : mu (tr w • x) = mu x := by
    rw [mu_apply, mu_apply, trS, trS, trS, cd_w, cd_w, cd_w, der_shp, der_shp, der_shp]
    have hx : eps (x.1 0) + eps (x.1 1) + eps (x.1 2) = 0 := x.2
    linear_combination hx
  rw [h]

theorem io_ker (x : S) : io x = 0 ↔ ∃ y, x = tr (w ^ 1) • y - y := by
  rw [pow_one]
  constructor
  · intro h
    have h0 : eps (x.1 0) = 0 := congrArg (fun z : An => z.1.1) h
    have h1 : eps (x.1 1) = 0 := congrArg (fun z : An => z.1.2) h
    have hm : mu x = 0 := congrArg (fun z : An => z.2.1) h
    have h2 : eps (x.1 2) = 0 := by
      have hx : eps (x.1 0) + eps (x.1 1) + eps (x.1 2) = 0 := x.2
      rwa [h0, h1, zero_add, zero_add] at hx
    have h3 : ∀ a, ∃ g, x.1 a = shp 1 g - g := by
      intro a
      obtain ⟨g, hg⟩ := exists_div (x.1 a)
      have h4 : eps (x.1 a) = 0 := by fin_cases a <;> assumption
      rw [h4, Finsupp.single_zero, add_zero] at hg
      exact ⟨g, hg⟩
    choose g hg using h3
    have h5 : ∀ a, der (x.1 a) = eps (g a) := fun a => by rw [hg a, map_sub, der_shp, add_sub_cancel_left]
    refine ⟨mk3 g (by rw [← h5, ← h5, ← h5]; exact hm), S_ext fun a => ?_⟩
    change x.1 a = (tr w • mk3 g _).1 a - g a
    rw [trS, cd_w]; exact hg a
  · rintro ⟨y, rfl⟩
    rw [map_sub, io_tr, sub_self]

theorem finsum_shift (f h : Pol) : ∑ᶠ k : ℤ, dotp (shp k (shp 1 f - f)) h = 0 := by
  let F : ℤ → F2 := fun k => dotp (shp k f) h
  have hF : F.support.Finite := by
    obtain ⟨m, hm⟩ := dotp_local one_ne_zero f h
    refine (Set.finite_Ioo (-(m : ℤ)) m).subset fun k hk => ?_
    rw [Set.mem_Ioo, ← abs_lt]
    by_contra hne
    refine hk ?_
    have h1 := hm k (not_lt.mp hne)
    rwa [mul_one] at h1
  have h1 : ∀ k, dotp (shp k (shp 1 f - f)) h = F (k + 1) - F k := by
    intro k
    have h2 : shp k (shp 1 f) = shp (k + 1) f := Finsupp.ext fun j => by
      rw [shp_apply, shp_apply, shp_apply]; congr 1; ring
    rw [map_sub, map_sub, h2]; rfl
  rw [finsum_congr h1, finsum_sub_distrib (hF.preimage (Set.injOn_of_injective (add_left_injective 1))) hF]
  exact sub_eq_zero.mpr (finsum_comp_equiv (Equiv.addRight (1 : ℤ)))

/-- a two-dimensional system with 16 anyons, obtained from the p-theory by identifying the translation `(1,1,1)` with the identity -/
def compact : P.AbelianCompactification w 1 An where
  B := AddMonoidHom.mk' (fun u => AddMonoidHom.mk' (fun v => frac 2 (form u v)) (fun v v' => by
      rw [← map_add]; congr 1; unfold form; simp only [Prod.fst_add, Prod.snd_add]; ring))
    (fun u u' => AddMonoidHom.ext fun v => by
      change frac 2 (form (u + u') v) = frac 2 (form u v) + frac 2 (form u' v)
      rw [← map_add]; congr 1; unfold form; simp only [Prod.fst_add, Prod.snd_add]; ring)
  symm u v := congrArg (frac 2) (form_symm u v)
  nondeg u h := form_nondeg u fun v => (injective_iff_map_eq_zero _).mp (frac_injective 2) _ (h v)
  τ := AddEquiv.refl _
  τ_B _ _ := rfl
  τ_pow _ := rfl
  ι := io
  ι_tr := io_tr
  ι_ker := io_ker
  ι_B o p x := by
    obtain ⟨p₀, hp₀, ho⟩ := o.2
    obtain ⟨a, ha⟩ := (planon_iff p₀).mp hp₀
    have h0 := mem_Sa ha o ho p.2
    have h1 : ∀ b, eps ((p : S).1 b) = 0 := by
      have h2 : ∀ b, b ≠ a → eps ((p : S).1 b) = 0 := fun b hb => by rw [h0 b hb, map_zero]
      have h3 : eps ((p : S).1 0) + eps ((p : S).1 1) + eps ((p : S).1 2) = 0 := (p : S).2
      intro b
      by_cases hb : b = a
      · subst hb
        fin_cases b
        · have e1 := h2 1 (by decide); have e2 := h2 2 (by decide); rwa [e1, e2, add_zero, add_zero] at h3
        · have e1 := h2 0 (by decide); have e2 := h2 2 (by decide); rwa [e1, e2, zero_add, add_zero] at h3
        · have e1 := h2 0 (by decide); have e2 := h2 1 (by decide); rwa [e1, e2, zero_add, zero_add] at h3
      · exact h2 b hb
    have h4 : form (io p) (io x) = 0 := by
      rw [io_apply, io_apply, h1, h1]
      change (0 : F2) * _ + 0 * _ + (0 + 0) * _ + mu (p : S) * 0 + 0 * _ = 0
      ring
    have h5 : ∀ k : ℤ, P.pair o (tr ((w ^ 1) ^ k) • p) x = dotp (shp k ((p : S).1 a)) (x.1 a) := by
      intro k
      change bb (tr ((w ^ 1) ^ k) • (p : S)) x = _
      have h6 : ∀ b, cd b ((w ^ 1) ^ k) = k := fun b => by
        change (k • ((1 : ℕ) • fun _ : Fin 3 => (1 : ℤ))) b = k
        simp
      rw [bb_apply, Finset.sum_eq_single a]
      · rw [trS, h6]
      · intro b _ hb; rw [trS, h0 b hb, map_zero, map_zero]; rfl
      · intro h; exact absurd (Finset.mem_univ a) h
    obtain ⟨g, hg⟩ := exists_div ((p : S).1 a)
    rw [h1, Finsupp.single_zero, add_zero] at hg
    change frac 2 (form (io p) (io x)) = _
    rw [h4, finsum_congr h5, hg]
    exact congrArg (frac 2) (finsum_shift g (x.1 a)).symm

theorem transverse (o : P.Orientation) : P.η (Additive.ofMul w) ∉ o.1 := by
  obtain ⟨p₀, hp₀, ho⟩ := o.2
  obtain ⟨a, ha⟩ := (planon_iff p₀).mp hp₀
  have h3 : fusion.orientation p₀ ≤ LinearMap.ker (LinearMap.proj a : (Fin 3 → ℝ) →ₗ[ℝ] ℝ) := by
    refine Submodule.span_le.mpr ?_
    rintro _ ⟨g', hg', rfl⟩
    have h4 : cd a g' = 0 := (only_stab ha g').mp hg'
    change ((cd a g' : ℤ) : ℝ) = 0
    rw [h4, Int.cast_zero]
  intro h
  have h5 : ((cd a w : ℤ) : ℝ) = 0 := h3 (by rw [show fusion.orientation p₀ = o.1 from ho]; exact h)
  rw [cd_w, Int.cast_one] at h5
  exact one_ne_zero h5

theorem trivial_on_D (q : P.Q) : ∃ p ∈ ⨆ o, P.planonModule o, P.π p = tr w • q - q := by
  have hd : ∀ x : S, tr w • x - x ∈ NN := fun x a => by
    change eps ((tr w • x).1 a - x.1 a) = 0
    rw [map_sub, trS, eps_shp, sub_self]
  choose x hx using fun o => (P.K o).mkQ_surjective (q o)
  refine ⟨∑ a, part (tr w • x (oo a) - x (oo a)) (hd _) a, Submodule.sum_mem _ fun a _ => Submodule.mem_iSup_of_mem (oo a) (part_mem _ (hd _) a), ?_⟩
  funext o
  obtain ⟨a, rfl⟩ := oo_surj o
  change (P.K (oo a)).mkQ (∑ b, part (tr w • x (oo b) - x (oo b)) (hd _) b) = tr w • q (oo a) - q (oo a)
  rw [← hx (oo a), ← map_smul, ← map_sub, ← sub_eq_zero, ← map_sub, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
  refine mem_K ?_
  change comp a (∑ b, part (tr w • x (oo b) - x (oo b)) (hd _) b - (tr w • x (oo a) - x (oo a))) = 0
  rw [map_sub, map_sum, Finset.sum_eq_single a, sub_eq_zero]
  · exact Pi.single_eq_same (M := fun _ => Pol) a _
  · intro b _ hb; exact Pi.single_eq_of_ne (M := fun _ => Pol) hb.symm _
  · intro h; exact absurd (Finset.mem_univ a) h

/-- **All hypotheses of Proposition 13(2) except `n ∣ m` hold for this p-theory with `m = 1`, and `C ≇ W₁`.** -/
theorem n_dvd_m_needed : P.PlanonModular ∧ (∀ a : P.Orientation, P.η (Additive.ofMul w) ∉ a.1) ∧
    (∀ q : P.Q, ∃ p ∈ ⨆ a, P.planonModule a, P.π p = tr w • q - q) ∧ (∀ M : An, ∃ y : S, compact.τ M - M = compact.ι y) ∧
    Nat.card P.C = 2 ∧ Nat.card P.W₁ = 4 := by
  exact ⟨planonModular, transverse, trivial_on_D, fun M => ⟨0, by rw [map_zero]; exact sub_self M⟩, card_C, card_W⟩

#print axioms n_dvd_m_needed

end Neg
